# src/soul_detector.py
import pickle
import numpy as np
from .features import extract_features

MODEL_PATH = "models/soul_model_v1.pkl"

def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)

def get_soul_score(code: str, language="python") -> float:
    features_dict = extract_features(code, language)
    # Convert to ordered array (must match training order!)
    feature_order = ["line_count", "comment_ratio", "has_todo", "perplexity", ...]  # define your list
    X = np.array([features_dict[k] for k in feature_order]).reshape(1, -1)

    model = load_model()  # or load once globally
    prob_human = model.predict_proba(X)[0][1]  # assuming class 1 = human
    soul_score = prob_human * 100
    return round(soul_score, 2)
