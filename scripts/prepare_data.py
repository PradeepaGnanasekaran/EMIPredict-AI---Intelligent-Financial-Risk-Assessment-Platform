import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data.load import load_clean

if __name__ == "__main__":
    df = load_clean(save=True)
    print("✅ Cleaned data saved successfully!")
    print(f"📊 Total records: {df.shape[0]}")
    print(f"📑 Total columns: {df.shape[1]}")
    print(f"📝 Columns: {list(df.columns)}")
