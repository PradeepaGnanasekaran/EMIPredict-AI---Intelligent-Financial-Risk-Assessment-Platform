from typing import Tuple
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from ..data.preprocess import NUM_COLS, CAT_COLS, TARGET_CLASS, TARGET_REG

DERIVED = ["dti","expense_to_income","affordability"]

def add_derived(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    total_exp = (
        df["monthly_rent"] + df["school_fees"] + df["college_fees"] +
        df["travel_expenses"] + df["groceries_utilities"] + df["other_monthly_expenses"] +
        df["current_emi_amount"]
    )
    # assume existing_loans is count; approximate burden as 5% of salary per loan
    loan_burden = df["existing_loans"] * 0.05 * df["monthly_salary"]
    denom = df["monthly_salary"].replace(0, np.nan).fillna(df["monthly_salary"].median())

    df["dti"] = ((total_exp + loan_burden) / denom).clip(0, 5)
    df["expense_to_income"] = (total_exp / denom).clip(0, 5)
    df["affordability"] = ((df["monthly_salary"] - total_exp) / (df["family_size"].replace(0, 1))).clip(-1e6, 1e6)
    return df

def make_preprocessor() -> ColumnTransformer:
    num = NUM_COLS + DERIVED
    cat = CAT_COLS
    num_pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
    cat_pipe = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                         ("ohe", OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("num", num_pipe, num), ("cat", cat_pipe, cat)])

def split_xy(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series, pd.Series]:
    df = add_derived(df)
    features = NUM_COLS + CAT_COLS + DERIVED
    X = df[features]
    y_cls = df[TARGET_CLASS] if TARGET_CLASS in df else None
    y_reg = df[TARGET_REG] if TARGET_REG in df else None
    return X, y_cls, y_reg
