# model/model_inference.py
import os
import pickle

_model = None

def load_model(path="model.pkl"):
    """Load and cache the sklearn model. Raises FileNotFoundError if missing."""
    global _model
    if _model is not None:
        return _model
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found: {path}. Train first with train_focus_model.py")
    with open(path, "rb") as f:
        _model = pickle.load(f)
    return _model

def predict(features, path="model.pkl"):
    """
    Predict label for one feature vector.
    Returns (label, confidence_float, prob_map_dict)
    - confidence_float may be None if model lacks predict_proba
    - prob_map_dict is empty if predict_proba unsupported
    """
    m = load_model(path)
    label = m.predict([features])[0]
    confidence = None
    prob_map = {}
    try:
        probs = m.predict_proba([features])[0]
        confidence = float(max(probs))
        prob_map = {m.classes_[i]: float(probs[i]) for i in range(len(probs))}
    except Exception:
        pass
    return label, confidence, prob_map