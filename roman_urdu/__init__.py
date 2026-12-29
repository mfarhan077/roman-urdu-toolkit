"""Roman Urdu Toolkit.

Understand Roman Urdu chat messages — the way 200M+ people in Pakistan
and India actually type on WhatsApp — with a tiny, dependency-free
Python library: spelling-variant normalization, intent detection,
date/time extraction, and Urdu number-word parsing.

>>> from roman_urdu import parse_message
>>> result = parse_message("kal shaam 7 baje appointment chahiye")
>>> result.intent
'booking'
"""

from .datetime_extract import extract_date, extract_datetime, extract_duration, extract_time
from .intent import INTENTS, detect_intent
from .normalize import normalize
from .numbers import find_numbers, parse_number_words
from .parser import ParsedMessage, parse_message

__version__ = "0.1.0"

__all__ = [
    "INTENTS",
    "ParsedMessage",
    "__version__",
    "detect_intent",
    "extract_date",
    "extract_datetime",
    "extract_duration",
    "extract_time",
    "find_numbers",
    "normalize",
    "parse_message",
    "parse_number_words",
]
