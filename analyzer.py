import os
import pickle
from typing import Dict, Any

from tone_analysis import analyze_tone
from urgency_detection import detect_urgency
from reply_style import suggest_reply_style


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODELS_DIR, "category_model.pkl")
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")


def _load_category_model():
    """Load the saved spam/ham model and TF-IDF vectorizer.

    Returns (model, vectorizer) or (None, None) if not available.
    """

    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        return None, None

    try:
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        with open(VECTORIZER_PATH, "rb") as f:
            vectorizer = pickle.load(f)
        return model, vectorizer
    except Exception:
        return None, None


def _predict_category(text: str) -> str:
    """Predict spam/ham category for the given text.

    Returns "spam" or "ham" when the model is available, otherwise "unknown".
    """
    model, vectorizer = _load_category_model()
    if model is None or vectorizer is None:
        return "unknown"

    X = vectorizer.transform([text])
    pred = model.predict(X)
    return str(pred[0]).lower()


def analyze_email(subject: str, message: str) -> Dict[str, Any]:
    """Analyze an email and return analysis results."""

    subject = subject or ""
    message = message or ""
    combined_text = f"{subject} {message}".strip()

    tone = analyze_tone(combined_text)
    urgency = detect_urgency(combined_text)
    category = _predict_category(combined_text)
    reply_style = suggest_reply_style(tone, urgency)

    return {
        "category": category,
        "tone": tone,
        "urgency": urgency,
        "reply_style": reply_style,
    }


if __name__ == "__main__":
    # Simple test example
    test_subject = "Project deadline reminder"
    test_message = (
        "Hi team, this is a reminder that the project deadline is next Friday. "
        "Please make sure all tasks are completed on time."
    )

    print("Running test analysis...")
    result = analyze_email(test_subject, test_message)
    print("Input:")
    print(f"  Subject: {test_subject}")
    print(f"  Message: {test_message}")
    print("\nAnalysis result:")
    for key, value in result.items():
        print(f"  {key}: {value}")

