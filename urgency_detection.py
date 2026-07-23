from typing import Literal


UrgencyLabel = Literal["High", "Medium", "Low"]


HIGH_URGENCY_KEYWORDS = {
    "urgent",
    "immediately",
    "asap",
    "right away",
    "within 24 hours",
    "final notice",
    "overdue",
    "expires tonight",
}

MEDIUM_URGENCY_KEYWORDS = {
    "reminder",
    "deadline",
    "soon",
    "this week",
    "tomorrow",
    "by end of day",
}


def detect_urgency(text: str) -> UrgencyLabel:
    """
    Simple keyword-based urgency detection.
    Returns "High", "Medium", or "Low".
    """
    lowered = (text or "").lower()

    high_score = sum(1 for kw in HIGH_URGENCY_KEYWORDS if kw in lowered)
    medium_score = sum(1 for kw in MEDIUM_URGENCY_KEYWORDS if kw in lowered)

    if high_score > 0:
        return "High"
    if medium_score > 0:
        return "Medium"
    return "Low"

