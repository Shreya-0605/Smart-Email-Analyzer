from typing import Literal


ToneLabel = Literal["Formal", "Informal", "Neutral"]


FORMAL_KEYWORDS = {
    "dear",
    "regards",
    "sincerely",
    "please",
    "attached",
    "kindly",
    "thank you",
    "apologies",
    "further information",
    "regarding",
}

INFORMAL_KEYWORDS = {
    "hey",
    "hi there",
    "what's up",
    "lol",
    "btw",
    "cheers",
    "thanks!",
    "thanks :",
    "see ya",
    "catch up",
    "wanna",
    "gonna",
}


def analyze_tone(text: str) -> ToneLabel:
    """
    Simple keyword-based tone detection.
    Returns "Formal", "Informal", or "Neutral".
    """
    lowered = (text or "").lower()

    formal_score = sum(1 for kw in FORMAL_KEYWORDS if kw in lowered)
    informal_score = sum(1 for kw in INFORMAL_KEYWORDS if kw in lowered)

    if formal_score > informal_score and formal_score > 0:
        return "Formal"
    if informal_score > formal_score and informal_score > 0:
        return "Informal"
    return "Neutral"

