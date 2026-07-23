from typing import Literal

from tone_analysis import ToneLabel
from urgency_detection import UrgencyLabel


def suggest_reply_style(tone: ToneLabel, urgency: UrgencyLabel) -> str:
    """
    Suggest a reply style description based on tone and urgency.
    Returns a short, actionable guideline.
    """
    tone = tone or "Neutral"
    urgency = urgency or "Low"

    if urgency == "High":
        if tone == "Formal":
            return (
                "Respond promptly with a clear, concise, and professional message. "
                "Acknowledge the urgency and outline immediate next steps."
            )
        if tone == "Informal":
            return (
                "Reply quickly in a friendly but focused manner. "
                "Confirm what you will do next and when."
            )
        return (
            "Send a quick, to-the-point response acknowledging the urgency. "
            "Provide specific actions and timelines."
        )

    if urgency == "Medium":
        if tone == "Formal":
            return (
                "Respond within a reasonable timeframe with a polite and structured message. "
                "Address each point and confirm expectations or deadlines."
            )
        if tone == "Informal":
            return (
                "Reply in a friendly tone, covering the main topics. "
                "Clarify any upcoming dates or deliverables."
            )
        return (
            "Provide a balanced, clear response summarizing key points. "
            "Clarify next steps and expected timing."
        )

    # Low urgency
    if tone == "Formal":
        return (
            "Reply politely when convenient, keeping the message concise yet courteous. "
            "Acknowledge receipt and provide any helpful information."
        )
    if tone == "Informal":
        return (
            "Respond casually and conversationally. "
            "You can keep the reply brief and friendly."
        )
    return (
        "Send a short, friendly reply. "
        "Acknowledge the message and respond at a relaxed pace."
    )

