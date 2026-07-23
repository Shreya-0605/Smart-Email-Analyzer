import os
import re
import pickle
from typing import List

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "dataset", "email_data.csv")
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODELS_DIR, "category_model.pkl")
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")


def clean_text(text: str) -> str:
    """
    Basic text cleaning:
    - Lowercase
    - Remove non-alphanumeric characters (keep spaces)
    - Collapse multiple spaces
    """
    if not isinstance(text, str):
        text = str(text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def load_and_prepare_data(path: str) -> pd.DataFrame:
   
    df = pd.read_csv(path)

    
    required_columns: List[str] = ["Subject", "Message", "Spam/Ham"]
    missing = [c for c in required_columns if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in dataset: {missing}")

   
    df = df.dropna(subset=["Spam/Ham"])

   
    df["Subject"] = df["Subject"].fillna("")
    df["Message"] = df["Message"].fillna("")
    df["text"] = (df["Subject"] + " " + df["Message"]).apply(clean_text)

    # Normalize labels to lowercase "spam"/"ham"
    df["label"] = df["Spam/Ham"].astype(str).str.strip().str.lower()
    return df[["text", "label"]]


def train_and_save_model() -> None:
    
    print(f"Loading data from {DATA_PATH} ...")
    data = load_and_prepare_data(DATA_PATH)
    X_text = data["text"].tolist()
    y = data["label"].tolist()

    print("Vectorizing text with TF-IDF ...")
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(X_text)

   
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Training Multinomial Naive Bayes classifier ...")
    model = MultinomialNB()
    model.fit(X_train, y_train)

    print("Evaluating model on hold-out set ...")
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))

    # Ensure models directory exists
    os.makedirs(MODELS_DIR, exist_ok=True)

    print(f"Saving model to {MODEL_PATH}")
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print(f"Saving vectorizer to {VECTORIZER_PATH}")
    with open(VECTORIZER_PATH, "wb") as f:
        pickle.dump(vectorizer, f)

    print("Training and saving completed successfully.")


if __name__ == "__main__":
    train_and_save_model() 