# models/model_inference.py
import os
import pickle

_model = None

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DEFAULT_MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

def load_model(path=DEFAULT_MODEL_PATH):
    """Load and cache the sklearn model. Raises FileNotFoundError if missing."""
    global _model

    if _model is not None:
        return _model

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Model file not found: {path}. Train first with train_focus_model.py"
        )
    
    with open(path, "rb") as f:
        _model = pickle.load(f)
    
    return _model

def predict(features, path=DEFAULT_MODEL_PATH):
    """
    Predict label for one feature vector.
    Returns (label, confidence_float, prob_map_dict)
    - confidence_float may be None if model lacks predict_proba
    - prob_map_dict is empty if predict_proba unsupported
    """
    m = load_model(path)

    # safety checks
    #if not isinstance(features, (list, tuple)):
    if not hasattr(features, "__len__"):
        raise ValueError("Features must be a list or tuple")

    if len(features) != 9:
        raise ValueError(f"Expected 9 features, got {len(features)}")

    label = m.predict([features])[0]
    label = str(label)  # ensure it's a string for consistent display
 
    confidence = None
    prob_map = {}

    try:
        probs = m.predict_proba([features])[0]
        confidence = float(max(probs))
        prob_map = {
            m.classes_[i]: float(probs[i]) for i in range(len(probs))
        }

    except Exception as e:
        # optional debug
        # print(f"[MODEL] predict_proba unavailable: {e}")
        pass
    return label, confidence, prob_map