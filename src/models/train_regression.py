import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
import mlflow
import mlflow.sklearn
from mlflow.models.signature import infer_signature
import requests

from ..data.load import load_clean
from ..features.build_features import make_preprocessor, split_xy
from ..utils.metrics import regression_metrics
from ..config import ARTIFACTS, MLFLOW_TRACKING_URI


def mlflow_server_alive(url: str) -> bool:
    try:
        r = requests.get(f"{url}/api/2.0/mlflow/experiments/list", timeout=3)
        return r.status_code == 200
    except Exception:
        return False


def train_and_select(random_state=42):
    mlflow_uri = MLFLOW_TRACKING_URI or "http://127.0.0.1:5000"
    mlflow_enabled = mlflow_server_alive(mlflow_uri)

    if mlflow_enabled:
        mlflow.set_tracking_uri(mlflow_uri)
        mlflow.set_experiment("EMI_Predictor_Regression")
        print(f"✅ MLflow server connected at {mlflow_uri}")
    else:
        print("⚠️ MLflow server not running — skipping MLflow logging.")

    # 🧼 Load data
    df = load_clean()
    X, _, y_reg = split_xy(df)

    # 🧼 Convert int columns to float in X directly
    for col in X.select_dtypes(include=["int", "int64"]).columns:
        X[col] = X[col].astype(float)

    Xtr, Xte, ytr, yte = train_test_split(X, y_reg, test_size=0.2, random_state=random_state)
    ytr = ytr.values.ravel()
    yte = yte.values.ravel()

    # 🧠 Input example for MLflow
    input_example = Xtr.iloc[:5].copy()
    for col in input_example.select_dtypes(include=["object"]).columns:
        input_example[col] = input_example[col].astype("object")

    fill_values = {
        "gender": "Male",
        "marital_status": "Single",
        "education": "Graduate",
        "employment_type": "Private",
        "company_type": "Private",
        "house_type": "Owned",
        "emi_scenario": "E-commerce"
    }
    for col, val in fill_values.items():
        if col in input_example.columns:
            input_example[col] = input_example[col].fillna(val)

    # 🧠 Models
    models = {
        "linreg": LinearRegression(),
        "rf": RandomForestRegressor(n_estimators=400, random_state=random_state, n_jobs=-1),
        "xgb": XGBRegressor(
            n_estimators=800,
            max_depth=6,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            tree_method="hist",
            random_state=random_state
        ),
    }

    pre = make_preprocessor()
    best_name, best_rmse, best_pipe = None, 1e18, None

    for name, mdl in models.items():
        print(f"🚀 Training {name}...")
        pipe = Pipeline([("pre", pre), ("model", mdl)])
        signature = infer_signature(Xtr, ytr)  # now without int type warnings ✅

        run_ctx = mlflow.start_run(run_name=f"regr_{name}") if mlflow_enabled else None

        pipe.fit(Xtr, ytr)
        preds = pipe.predict(Xte)
        metrics = regression_metrics(yte, preds)
        print(f"✅ {name} RMSE: {metrics['rmse']:.2f}")

        if mlflow_enabled:
            for k, v in metrics.items():
                mlflow.log_metric(k, float(v))
            mlflow.set_tags({
                "model_type": "regression",
                "algorithm": name,
                "dataset": "emi_prediction_dataset"
            })
            mlflow.sklearn.log_model(
                pipe,
                name="model",
                input_example=input_example,
                signature=signature,
                pip_requirements=[
                    "scikit-learn==1.6.1",
                    "xgboost",
                    "pandas",
                    "numpy"
                ]
            )
            mlflow.end_run()

        if metrics["rmse"] < best_rmse:
            best_name, best_rmse, best_pipe = name, metrics["rmse"], pipe
            print(f"✅ New best model: {best_name} (RMSE={best_rmse:.2f})")

    joblib.dump(best_pipe, ARTIFACTS / "regressor.joblib")
    print(f"🏆 Best Regressor: {best_name} | RMSE: {best_rmse:.2f}")
    if not mlflow_enabled:
        print("ℹ️ Training completed without MLflow logging.")
    return best_name, best_rmse
