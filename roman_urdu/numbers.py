"""Urdu number-word parsing for Roman Urdu text.

Parses words like "ek", "do", "teen", "das", "bees", "pachaas", "sau"
and compounds like "do sau" (200) or "ek hazaar paanch sau" (1500).
"""

from __future__ import annotations

import re

ONES: dict[str, int] = {
    "ek": 1,
    "do": 2,
    "teen": 3,
    "chaar": 4,
    "char": 4,
    "paanch": 5,
    "panch": 5,
    "chhe": 6,
    "chay": 6,
    "saat": 7,
    "aath": 8,
    "nau": 9,
    "das": 10,
    "gyarah": 11,
    "gyara": 11,
    "barah": 12,
    "bara": 12,
    "terah": 13,
    "tera": 13,
    "chaudah": 14,
    "chauda": 14,
    "pandrah": 15,
    "pandra": 15,
    "solah": 16,
    "sola": 16,
    "satrah": 17,
    "satra": 17,
    "atharah": 18,
    "athara": 18,
    "unnees": 19,
    "unnis": 19,
}

TENS: dict[str, int] = {
    "bees": 20,
    "ikkees": 21,
    "baees": 22,
    "teees": 23,
    "chaubees": 24,
    "pachchees": 25,
    "chhabbees": 26,
    "sattaees": 27,
    "atthaaees": 28,
    "untees": 29,
    "tees": 30,
    "iktees": 31,
    "battees": 32,
    "taintees": 33,
    "chauntees": 34,
    "paintees": 35,
    "chhattees": 36,
    "saintees": 37,
    "artees": 38,
    "untaalees": 39,
    "chaalees": 40,
    "iktaalees": 41,
    "bayaalees": 42,
    "taintaalees": 43,
    "chavaalees": 44,
    "paintaalees": 45,
    "chhiyaalees": 46,
    "saintaalees": 47,
    "artaalees": 48,
    "unchaas": 49,
    "pachaas": 50,
    "ikyaavan": 51,
    "baavan": 52,
    "tirpan": 53,
    "chauvan": 54,
    "pachpan": 55,
    "chhappan": 56,
    "sattaavan": 57,
    "atthaavan": 58,
    "unsath": 59,
    "saath": 60,
    "iksath": 61,
    "baasath": 62,
    "tirsath": 63,
    "chausath": 64,
    "painsath": 65,
    "chhiyaasath": 66,
    "sarsath": 67,
    "arsath": 68,
    "unhattar": 69,
    "sattar": 70,
    "ikhattar": 71,
    "bahattar": 72,
    "tihattar": 73,
    "chauhattar": 74,
    "pachhattar": 75,
    "chhihattar": 76,
    "sathattar": 77,
    "athhattar": 78,
    "unaasi": 79,
    "assi": 80,
    "ikyaasi": 81,
    "bayaasi": 82,
    "tiraasi": 83,
    "chauraasi": 84,
    "pachaasi": 85,
    "chhiyaasi": 86,
    "sattaasi": 87,
    "atthaasi": 88,
    "navaasi": 89,
    "navay": 90,
    "ikyaanvay": 91,
    "baanvay": 92,
    "tiraanvay": 93,
    "chauraanvay": 94,
    "pachaanvay": 95,
    "chhiyaanvay": 96,
    "sattaanvay": 97,
    "atthaanvay": 98,
    "ninaanvay": 99,
}

MULTIPLIERS: dict[str, int] = {
    "sau": 100,
    "so": 100,
    "hazaar": 1_000,
    "hazar": 1_000,
    "lakh": 100_000,
    "laakh": 100_000,
    "crore": 10_000_000,
    "karor": 10_000_000,
}

_WORDS = {**ONES, **TENS}


def parse_number_words(text: str) -> int | None:
    """Parse the first Urdu number expression found in *text*.

    Handles plain digits, number words, and compounds with multipliers.

    >>> parse_number_words("fees paanch sau rupay hai")
    500
    >>> parse_number_words("ek hazaar do sau")
    1200
    >>> parse_number_words("koi number nahi")
    """
    if not text:
        return None
    tokens = re.findall(r"[a-z]+|\d+", text.lower())
    total = 0
    current = 0
    found = False
    for token in tokens:
        if token.isdigit():
            current += int(token)
            found = True
        elif token in _WORDS:
            current += _WORDS[token]
            found = True
        elif token in MULTIPLIERS:
            multiplier = MULTIPLIERS[token]
            if multiplier >= 1000:
                total += (current or 1) * multiplier
                current = 0
            else:
                current = (current or 1) * multiplier
            found = True
        elif found:
            break
    if not found:
        return None
    return total + current


def find_numbers(text: str) -> list[int]:
    """Return every standalone number (digits or words) in *text*."""
    if not text:
        return []
    results: list[int] = []
    tokens = re.findall(r"[a-z]+|\d+", text.lower())
    buffer: list[str] = []

    def flush() -> None:
        if buffer:
            value = parse_number_words(" ".join(buffer))
            if value is not None:
                results.append(value)
            buffer.clear()

    for token in tokens:
        if token.isdigit() or token in _WORDS or token in MULTIPLIERS:
            buffer.append(token)
        else:
            flush()
    flush()
    return results
