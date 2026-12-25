"""High-level message parsing: intent + datetime + entities."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date, datetime

from .datetime_extract import extract_date, extract_datetime, extract_time
from .intent import detect_intent
from .normalize import normalize
from .numbers import find_numbers


@dataclass
class ParsedMessage:
    """Structured result of parsing one Roman Urdu message."""

    original: str
    normalized: str
    intent: str
    datetime: datetime | None = None
    numbers: list[int] = field(default_factory=list)

    @property
    def date(self) -> date | None:
        return self.datetime.date() if self.datetime else None

    def to_dict(self) -> dict:
        """Return a JSON-serializable dict (datetime as ISO string)."""
        data = asdict(self)
        data["datetime"] = (
            self.datetime.isoformat() if self.datetime else None
        )
        return data


def parse_message(text: str, today: date | None = None) -> ParsedMessage:
    """Parse a Roman Urdu message into intent, datetime, and numbers.

    >>> result = parse_message("kal shaam 7 baje appointment chahiye")
    >>> result.intent
    'booking'
    >>> result.datetime.hour
    19
    """
    return ParsedMessage(
        original=text,
        normalized=normalize(text),
        intent=detect_intent(text),
        datetime=extract_datetime(text, today=today),
        numbers=find_numbers(normalize(text)),
    )


__all__ = [
    "ParsedMessage",
    "parse_message",
    "extract_date",
    "extract_time",
    "extract_datetime",
]
