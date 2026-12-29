"""Date and time extraction from Roman Urdu messages.

Understands relative days ("aaj", "kal", "parson", "agle hafte"),
parts of the day ("subah", "dopahar", "shaam", "raat"), clock times
with digits or Urdu number words ("3 baje", "saade teen baje",
"dhai baje"), and explicit dates ("25 december", "25/12").
"""

from __future__ import annotations

import re
from datetime import date, datetime, time, timedelta

from .normalize import normalize
from .numbers import ONES, TENS

_DAY_OFFSETS: dict[str, int] = {
    "aaj": 0,
    "kal": 1,  # In booking contexts "kal" means tomorrow.
    "parson": 2,
    "tarson": 3,
}

# Default clock time when only a part of day is mentioned.
_PART_OF_DAY_DEFAULT: dict[str, time] = {
    "subah": time(9, 0),
    "dopahar": time(13, 0),
    "shaam": time(17, 0),
    "raat": time(20, 0),
}

_MONTHS: dict[str, int] = {
    "january": 1,
    "jan": 1,
    "february": 2,
    "feb": 2,
    "march": 3,
    "mar": 3,
    "april": 4,
    "apr": 4,
    "may": 5,
    "june": 6,
    "jun": 6,
    "july": 7,
    "jul": 7,
    "august": 8,
    "aug": 8,
    "september": 9,
    "sep": 9,
    "october": 10,
    "oct": 10,
    "november": 11,
    "nov": 11,
    "december": 12,
    "dec": 12,
}

_NUMBER_WORDS = {**ONES, **TENS}
# Fractional hour words used with clock times.
_FRACTIONS: dict[str, int] = {"saade": 30, "sawa": 15, "paune": -15}
_SPECIAL_HOURS: dict[str, tuple[int, int]] = {
    "dhai": (2, 30),
    "derh": (1, 30),
}


def _word_to_int(token: str) -> int | None:
    if token.isdigit():
        return int(token)
    return _NUMBER_WORDS.get(token)


def extract_duration(text: str) -> timedelta | None:
    """Return the first explicit hour or minute duration, not a clock time."""
    pattern = r"(?<![\w:./-])([a-z]+|\d{1,9})\s+(ghanta|minutes?)\b"
    for match in re.finditer(pattern, normalize(text)):
        amount, unit = match.groups()
        if amount == "aadha" and unit == "ghanta":
            return timedelta(minutes=30)
        value = _word_to_int(amount)
        if value is not None:
            return timedelta(hours=value) if unit == "ghanta" else timedelta(minutes=value)
    return None


def extract_date(text: str, today: date | None = None) -> date | None:
    """Extract a calendar date from a Roman Urdu message, if present."""
    normalized = normalize(text)
    base = today or date.today()

    # Explicit "25 december" / "25 dec".
    match = re.search(
        r"\b(\d{1,2})\s+(" + "|".join(_MONTHS) + r")\b", normalized
    )
    if match:
        day, month = int(match.group(1)), _MONTHS[match.group(2)]
        try:
            candidate = date(base.year, month, day)
        except ValueError:
            return None
        if candidate < base:
            candidate = date(base.year + 1, month, day)
        return candidate

    # Explicit "25/12" or "25-12-2026".
    match = re.search(r"\b(\d{1,2})[/-](\d{1,2})(?:[/-](\d{2,4}))?\b", normalized)
    if match:
        day, month = int(match.group(1)), int(match.group(2))
        year = int(match.group(3)) if match.group(3) else base.year
        if year < 100:
            year += 2000
        try:
            candidate = date(year, month, day)
        except ValueError:
            return None
        if not match.group(3) and candidate < base:
            candidate = date(year + 1, month, day)
        return candidate

    if re.search(r"\bagla hafta\b|\bagla haft", normalized):
        return base + timedelta(days=7)

    for word, offset in _DAY_OFFSETS.items():
        if re.search(rf"\b{word}\b", normalized):
            return base + timedelta(days=offset)
    return None


def extract_time(text: str) -> time | None:
    """Extract a clock time from a Roman Urdu message, if present."""
    normalized = normalize(text)
    tokens = normalized.split()

    part_of_day = next(
        (part for part in _PART_OF_DAY_DEFAULT if part in tokens), None
    )

    hour: int | None = None
    minute = 0

    # "dhai baje" (2:30), "derh baje" (1:30)
    for word, (h, m) in _SPECIAL_HOURS.items():
        if word in tokens:
            hour, minute = h, m
            break

    # "saade teen baje" (3:30), "sawa teen" (3:15), "paune teen" (2:45)
    if hour is None:
        for index, token in enumerate(tokens):
            if token in _FRACTIONS and index + 1 < len(tokens):
                value = _word_to_int(tokens[index + 1])
                if value is not None:
                    offset = _FRACTIONS[token]
                    if offset < 0:
                        hour, minute = value - 1, 60 + offset
                    else:
                        hour, minute = value, offset
                    break

    # "3 baje", "teen baje", "3:30 baje", "3.30"
    if hour is None:
        match = re.search(r"\b(\d{1,2})[:.](\d{2})\b", normalized)
        if match:
            hour, minute = int(match.group(1)), int(match.group(2))
    if hour is None and "baje" in tokens:
        index = tokens.index("baje")
        if index > 0:
            value = _word_to_int(tokens[index - 1])
            if value is not None:
                hour = value

    if hour is None:
        if part_of_day:
            return _PART_OF_DAY_DEFAULT[part_of_day]
        return None

    # Apply AM/PM from part of day: subah = AM, dopahar/shaam/raat = PM.
    if part_of_day in ("dopahar", "shaam", "raat") and hour < 12:
        hour += 12
    elif part_of_day == "subah" and hour == 12:
        hour = 0

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return time(hour, minute)


def extract_datetime(
    text: str, today: date | None = None
) -> datetime | None:
    """Extract a full datetime; missing date defaults to today/tomorrow.

    If a time is given without a date, today is used, rolling to
    tomorrow when that time has already passed. If a date is given
    without a time, midnight at the start of that date is returned.
    """
    found_date = extract_date(text, today=today)
    found_time = extract_time(text)
    if found_date is None and found_time is None:
        return None
    base = today or date.today()
    if found_date is None:
        found_date = base
        if found_time is not None and datetime.combine(
            found_date, found_time
        ) < datetime.now().replace(second=0, microsecond=0):
            found_date = base + timedelta(days=1)
    return datetime.combine(found_date, found_time or time(0, 0))
