import os, joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
import mlflow

from ..data.load import load_clean
from ..features.build_features import make_preprocessor, split_xy
from ..utils.metrics import classification_metrics
from ..config import ARTIFACTS, MLFLOW_TRACKING_URI

def train_and_select(random_state=42):
    df = load_clean()
    X, y_cls, _ = split_xy(df)
    le = LabelEncoder()
    y = le.fit_transform(y_cls)

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=random_state)

    models = {
        "logreg": LogisticRegression(max_iter=1000),
        "rf": RandomForestClassifier(n_estimators=400, random_state=random_state, n_jobs=-1),
        "xgb": XGBClassifier(
            n_estimators=600, max_depth=6, learning_rate=0.05,
            subsample=0.8, colsample_bytree=0.8, eval_metric="mlogloss",
            tree_method="hist", random_state=random_state
        ),
    }

    pre = make_preprocessor()

    best_name, best_score, best_pipe = None, -1, None
    for name, mdl in models.items():
        pipe = Pipeline([("pre", pre), ("model", mdl)])
        run_ctx = None
        if MLFLOW_TRACKING_URI:
            mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
            run_ctx = mlflow.start_run(run_name=f"classif_{name}")
        pipe.fit(Xtr, ytr)
        preds = pipe.predict(Xte)
        proba = getattr(pipe.named_steps["model"], "predict_proba", lambda X: None)(pipe.named_steps["pre"].transform(Xte))
        metrics = classification_metrics(yte, preds, proba, labels=list(range(len(le.classes_))))
        if run_ctx:
            for k, v in metrics.items(): mlflow.log_metric(k, float(v))
            mlflow.sklearn.log_model(pipe, artifact_path="model")
            mlflow.end_run()
        if metrics["f1"] > best_score:
            best_name, best_score, best_pipe = name, metrics["f1"], pipe

    # save artifacts
    joblib.dump(best_pipe, ARTIFACTS / "classifier.joblib")
    joblib.dump(le, ARTIFACTS / "class_label_encoder.joblib")
    return best_name, best_score
