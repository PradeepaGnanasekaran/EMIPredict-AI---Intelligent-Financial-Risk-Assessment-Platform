from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW = DATA_DIR / "raw" / "emi_prediction_dataset.csv"
PROC = DATA_DIR / "processed" / "emi_dataset_clean.parquet"
ARTIFACTS = ROOT / "artifacts"
ARTIFACTS.mkdir(exist_ok=True)

# optional: set MLFLOW_TRACKING_URI env before training to enable logging
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "").strip()
