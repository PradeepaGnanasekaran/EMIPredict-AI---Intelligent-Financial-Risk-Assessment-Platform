import joblib
from pathlib import Path

def load_local_models():
    artifacts_path = Path(__file__).resolve().parents[2] / "artifacts"
    classifier = joblib.load(artifacts_path / "classifier.joblib")
    regressor = joblib.load(artifacts_path / "regressor.joblib")
    label_encoder = joblib.load(artifacts_path / "class_label_encoder.joblib")
    return classifier, regressor, label_encoder
