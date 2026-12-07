import pandas as pd
from . import preprocess
from ..config import RAW, PROC

def load_raw() -> pd.DataFrame:
    # 👇 Low memory off to avoid DtypeWarning
    return pd.read_csv(RAW, low_memory=False)

def load_clean(save=True) -> pd.DataFrame:
    df = load_raw()
    df = preprocess.clean(df)
    if save:
        PROC.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(PROC, index=False)
    return df
