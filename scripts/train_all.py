import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models.train_classification import train_and_select as train_cls
from src.models.train_regression import train_and_select as train_reg

if __name__ == "__main__":
    print("🚀 Starting model training...")
    name, f1 = train_cls()
    print(f"✅ Best classifier: {name} (macro-F1={f1:.3f})")
    name, rmse = train_reg()
    print(f"✅ Best regressor:  {name} (RMSE={rmse:.1f})")
    print("💾 Saved models in artifacts/")
