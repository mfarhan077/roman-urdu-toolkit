"""Intent detection for Roman Urdu chat messages.

Rule-based keyword scoring tuned for WhatsApp chatbot traffic in
Pakistan: appointment booking, cancellation, rescheduling, greetings,
price inquiries, and thanks. Input is expected to be normalized first
(see :mod:`roman_urdu.normalize`), but raw text works too because
:func:`detect_intent` normalizes internally.
"""

from __future__ import annotations

import re

from .normalize import normalize

# Intent -> phrases/keywords (canonical spellings, matched as substrings
# of the normalized message). Order matters: more specific intents are
# checked before generic ones.
_INTENT_KEYWORDS: dict[str, tuple[str, ...]] = {
    "cancellation": (
        "cancel",
        "mansookh",
        "appointment khatam",
        "nahi aa sakta",
        "nahi aa sakti",
        "nahi aana",
        "band kar dein",
        "khatam kar dein",
    ),
    "reschedule": (
        "reschedule",
        "tabdeel",
        "badal",
        "waqt badal",
        "time badal",
        "aage kar dein",
        "peeche kar dein",
        "dusra waqt",
        "doosra waqt",
    ),
    "price_inquiry": (
        "kitne paisa",
        "kitne rupay",
        "fees kitne",
        "fees kya",
        "price",
        "charges",
        "kitne hain",
        "kitne lagein",
        "rate kya",
    ),
    "booking": (
        "appointment",
        "booking",
        "book kar",
        "time chahiye",
        "waqt chahiye",
        "milna hai",
        "dikhana hai",
        "checkup",
        "number lagana",
        "number laga",
    ),
    "greeting": (
        "assalamualaikum",
        "walaikumassalam",
        "hello",
        "hi",
        "hey",
        "adaab",
        "khush aamdeed",
    ),
    "thanks": (
        "shukriya",
        "thank you",
        "thanks",
        "jazakallah",
        "meherbani",
        "nawazish",
    ),
}

INTENTS = tuple(_INTENT_KEYWORDS) + ("unknown",)


def detect_intent(text: str) -> str:
    """Return the most likely intent of a Roman Urdu message.

    One of: ``booking``, ``cancellation``, ``reschedule``,
    ``price_inquiry``, ``greeting``, ``thanks``, ``unknown``.

    >>> detect_intent("kal 3 baje appointment chahiye")
    'booking'
    >>> detect_intent("meri appointment cancel kar dein")
    'cancellation'
    >>> detect_intent("fees kitne hain?")
    'price_inquiry'
    """
    normalized = normalize(text)
    if not normalized:
        return "unknown"
    best_intent = "unknown"
    best_score = 0
    for intent, keywords in _INTENT_KEYWORDS.items():
        score = 0
        for keyword in keywords:
            if re.search(rf"\b{re.escape(keyword)}\b", normalized):
                # Longer phrases are stronger signals than single words.
                score += 1 + keyword.count(" ")
        if score > best_score:
            best_intent = intent
            best_score = score
    return best_intent
