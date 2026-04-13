"""
model_utils.py
Loads model + vectorizer and predicts sentiment safely.
Works with sklearn 1.6, 1.7, 1.8+
"""
import pickle
import os
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH      = os.path.join(_BASE, "model.pkl")
VECTORIZER_PATH = os.path.join(_BASE, "vectorizer.pkl")


def load_model():
    """Returns (model, vectorizer)."""
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(VECTORIZER_PATH, "rb") as f:
        vectorizer = pickle.load(f)
    return model, vectorizer


def _safe_confidence(model, vector) -> float:
    """
    Returns a confidence score between 0.5 and 1.0.
    Uses predict_proba if available and working,
    falls back to decision_function otherwise.
    """
    try:
        proba = model.predict_proba(vector)[0]
        return float(np.max(proba))
    except Exception:
        pass

    # fallback: sigmoid of |decision score|
    try:
        score = model.decision_function(vector)[0]
        if hasattr(score, "__len__"):
            score = float(np.max(np.abs(score)))
        else:
            score = float(abs(score))
        # sigmoid squeeze to (0.5, 1.0)
        confidence = 1 / (1 + np.exp(-score))
        return float(confidence)
    except Exception:
        return 0.65   # safe default


def predict_sentiment(text: str, model, vectorizer) -> str:
    """Returns 'Positive' or 'Negative'."""
    vector     = vectorizer.transform([text])
    raw        = model.predict(vector)[0]
    label_map  = {
        "positive": "Positive",
        "negative": "Negative",
        "neutral":  "Neutral",
        1: "Positive",
        0: "Negative",
    }
    return label_map.get(raw, str(raw).title())


def get_confidence(text: str, model, vectorizer) -> float:
    """Returns confidence score 0.0–1.0."""
    vector = vectorizer.transform([text])
    return _safe_confidence(model, vector)