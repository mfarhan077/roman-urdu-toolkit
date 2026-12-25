"""Normalization of Roman Urdu spelling variants.

Roman Urdu has no standard spelling: the same word is typed many ways
("chahiye", "chahye", "chaiye"). This module maps common variants to a
single canonical form so downstream intent and date/time extraction can
match reliably.
"""

from __future__ import annotations

import re

# Canonical form -> known spelling variants (all lowercase).
_VARIANTS: dict[str, tuple[str, ...]] = {
    "aaj": ("aj", "aajj"),
    "kal": ("kall", "kl"),
    "parson": ("parso", "parsoon", "parsonn"),
    "subah": ("subha", "subh", "sabah"),
    "shaam": ("sham", "shaamm", "shamm"),
    "raat": ("rat", "raatt"),
    "dopahar": ("dopehar", "dupahar", "dopher"),
    "baje": ("bajay", "bajy", "bjy", "bajje"),
    "chahiye": ("chahye", "chaiye", "chahiyay", "chaahiye"),
    "appointment": ("apointment", "appointmnt", "appoinment"),
    "cancel": ("kansal", "cancle", "cancelled", "canceled"),
    "reschedule": ("reschedul", "re-schedule"),
    "shukriya": ("shukria", "shukrya", "shukriyaa"),
    "assalamualaikum": (
        "assalamu alaikum",
        "assalam o alaikum",
        "asalamualaikum",
        "salam",
        "assalamualaikum",
    ),
    "walaikumassalam": ("walaikum assalam", "walekumassalam"),
    "kitne": ("kitnay", "kitna", "kitni", "kitny"),
    "paisa": ("paisay", "paise", "pese", "paisey"),
    "rupay": ("rupees", "rupaye", "rupiya", "rs"),
    "fees": ("fee", "feess"),
    "doctor": ("dr", "docter", "daktar"),
    "clinic": ("clinik", "clinc"),
    "waqt": ("wakt", "waqat"),
    "ghanta": ("ghante", "ghantay", "ghanta", "ghnta"),
    "aadha": ("adha", "aadhaa", "ada"),
    "saade": ("sade", "saadhe", "sadhe"),
    "sawa": ("sava", "sawaa"),
    "paune": ("pone", "paunay", "ponay"),
    "dhai": ("dhaai", "dhayee"),
    "derh": ("dedh", "derhh"),
    "mujhe": ("mujhy", "muje", "mujhay"),
    "mera": ("meri", "mere", "mera"),
    "karna": ("krna", "karnaa"),
    "kar": ("kr", "karr"),
    "hai": ("hy", "h", "haii"),
    "hain": ("hen", "hain"),
    "nahi": ("nahin", "nhi", "nai", "nahii"),
    "badal": ("badalna", "badal dein", "badaldein"),
    "tabdeel": ("tabdeeli", "tabdil"),
    "agla": ("agli", "agle", "aglay"),
    "hafta": ("hafte", "haftay", "week"),
    "mahina": ("mahine", "month"),
}

# Build reverse lookup: variant -> canonical. Multi-word variants are
# handled separately before token-level replacement.
_SINGLE: dict[str, str] = {}
_MULTI: list[tuple[str, str]] = []
for canonical, variants in _VARIANTS.items():
    for variant in variants:
        if " " in variant:
            _MULTI.append((variant, canonical))
        else:
            _SINGLE[variant] = canonical
_MULTI.sort(key=lambda pair: -len(pair[0]))

_PUNCT_RE = re.compile(r"[^\w\s:/.-]", re.UNICODE)
_SPACE_RE = re.compile(r"\s+")


def normalize(text: str) -> str:
    """Return a normalized form of a Roman Urdu message.

    Lowercases, strips punctuation, collapses whitespace, and maps known
    spelling variants to their canonical form.

    >>> normalize("Kal 3 bajay appointment chaiye!")
    'kal 3 baje appointment chahiye'
    """
    if not text:
        return ""
    result = text.lower().strip()
    result = _PUNCT_RE.sub(" ", result)
    result = _SPACE_RE.sub(" ", result).strip()
    for variant, canonical in _MULTI:
        result = re.sub(rf"\b{re.escape(variant)}\b", canonical, result)
    tokens = [_SINGLE.get(token, token) for token in result.split(" ")]
    return " ".join(tokens)
