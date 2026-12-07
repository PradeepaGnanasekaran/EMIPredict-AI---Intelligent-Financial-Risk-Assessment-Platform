# src/utils/metrics.py
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

def classification_metrics(y_true, y_pred, y_proba=None, labels=None):
    m = dict(
        accuracy=accuracy_score(y_true, y_pred),
        precision=precision_score(y_true, y_pred, average="macro", zero_division=0),
        recall=recall_score(y_true, y_pred, average="macro", zero_division=0),
        f1=f1_score(y_true, y_pred, average="macro", zero_division=0),
    )
    if y_proba is not None and labels is not None:
        try:
            m["roc_auc_macro"] = roc_auc_score(y_true, y_proba, multi_class="ovr", average="macro", labels=labels)
        except Exception:
            pass
    return m

def _rmse_compatible(y_true, y_pred):
    # Works on old & new scikit-learn
    try:
        return mean_squared_error(y_true, y_pred, squared=False)
    except TypeError:
        return float(np.sqrt(mean_squared_error(y_true, y_pred)))

def regression_metrics(y_true, y_pred):
    rmse = _rmse_compatible(y_true, y_pred)
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    # guard against divide-by-zero
    y_true_safe = np.asarray(y_true, dtype=float)
    denom = np.where(np.abs(y_true_safe) < 1e-9, 1e-9, y_true_safe)
    mape = float(np.mean(np.abs((y_true_safe - np.asarray(y_pred, dtype=float)) / denom)) * 100.0)
    return dict(rmse=rmse, mae=mae, r2=r2, mape=mape)
