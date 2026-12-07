import pandas as pd
df = pd.read_parquet("data/processed/emi_dataset_clean.parquet")
print(df.columns)
print(df["max_monthly_emi"].head())
print(df["max_monthly_emi"].isna().sum())

import numpy as np
NUM_COLS = [
    "age","monthly_salary","years_of_employment","monthly_rent","family_size","dependents",
    "school_fees","college_fees","travel_expenses","groceries_utilities","other_monthly_expenses",
    "existing_loans","current_emi_amount","credit_score","bank_balance","emergency_fund",
    "requested_amount","requested_tenure"
]

CAT_COLS = [
    "gender","marital_status","education","employment_type",
    "company_type","house_type","emi_scenario"
]

TARGET_CLASS = "emi_eligibility"
TARGET_REG = "max_monthly_emi"

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # numeric type conversion
    for c in NUM_COLS:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    # categorical conversion
    for c in CAT_COLS:
        if c in df.columns:
            df[c] = df[c].astype("string").str.strip()

    # clip realistic ranges
    if "age" in df.columns:
        df["age"] = df["age"].clip(18, 75)
    if "credit_score" in df.columns:
        df["credit_score"] = df["credit_score"].clip(300, 850)

    # fill numeric with median
    num_medians = df[NUM_COLS].median(numeric_only=True)
    df[NUM_COLS] = df[NUM_COLS].fillna(num_medians)

    # fill categorical with mode
    for c in CAT_COLS:
        if c in df.columns:
            mode = df[c].mode(dropna=True)
            if not mode.empty:
                df[c] = df[c].fillna(mode.iloc[0])
            else:
                df[c] = df[c].fillna("Unknown")

    # handle existing_loans
    if "existing_loans" in df.columns:
        df["existing_loans"] = df["existing_loans"].fillna(0)

    # handle dti
    if "dti" not in df.columns:
        total_exp = (
            df.get("monthly_rent", 0) + df.get("school_fees", 0) + df.get("college_fees", 0) +
            df.get("travel_expenses", 0) + df.get("groceries_utilities", 0) +
            df.get("other_monthly_expenses", 0) + df.get("current_emi_amount", 0)
        )
        loan_burden = df.get("existing_loans", 0) * 0.05 * df["monthly_salary"]
        denom = df["monthly_salary"].replace(0, np.nan).fillna(df["monthly_salary"].median())
        df["dti"] = ((total_exp + loan_burden) / denom).clip(0, 5)
    else:
        df["dti"] = df["dti"].fillna(0)

    # clean target class
    if TARGET_CLASS in df.columns:
        df[TARGET_CLASS] = (
            df[TARGET_CLASS].astype("string")
            .str.replace(" ", "_")
            .str.title()
            .fillna("Not_Eligible")
        )

    # clean target regression
    if TARGET_REG in df.columns:
        df[TARGET_REG] = pd.to_numeric(df[TARGET_REG], errors="coerce").fillna(0).clip(0)


    return df


