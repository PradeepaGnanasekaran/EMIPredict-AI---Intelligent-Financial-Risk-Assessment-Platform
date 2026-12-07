import joblib
from pathlib import Path
import streamlit as st

@st.cache_resource
def load_local_models():
    root = Path(__file__).resolve().parents[1] / "artifacts"
    clf = joblib.load(root / "classifier.joblib")
    reg = joblib.load(root / "regressor.joblib")
    label_encoder = joblib.load(root / "class_label_encoder.joblib")
    return clf, reg, label_encoder