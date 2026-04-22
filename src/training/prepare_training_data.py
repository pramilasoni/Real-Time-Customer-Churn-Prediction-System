import pandas as pd
import numpy as np
from pathlib import Path

RAW_DATA_PATH = "data/raw/customer_data.csv"
OUTPUT_PATH = "data/processed/training_data.csv"

CURRENT_DATE = pd.Timestamp("2026-04-22")
RANDOM_SEED = 42


def load_data() -> pd.DataFrame:
    df = pd.read_csv(RAW_DATA_PATH)
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Fix TotalCharges
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna(subset=["TotalCharges"]).reset_index(drop=True)

    return df


def create_simulated_system_fields(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    rng = np.random.default_rng(RANDOM_SEED)

    df["customer_id"] = df["customerID"]
    df["current_date"] = CURRENT_DATE

    # Simulate cancellation from original churn column
    df["is_cancelled"] = df["Churn"].map({"Yes": 1, "No": 0}).fillna(0).astype(int)

    churn_yes_mask = df["Churn"] == "Yes"
    churn_no_mask = df["Churn"] == "No"

    df.loc[churn_yes_mask, "days_since_last_activity"] = rng.integers(
        18, 60, size=churn_yes_mask.sum()
    )
    df.loc[churn_no_mask, "days_since_last_activity"] = rng.integers(
        0, 25, size=churn_no_mask.sum()
    )

    df["days_since_last_activity"] = df["days_since_last_activity"].fillna(0).astype(int)

    df["last_activity_date"] = df["current_date"] - pd.to_timedelta(
        df["days_since_last_activity"], unit="D"
    )

    return df


def create_business_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["support_risk"] = np.where(df["TechSupport"] == "No", 1, 0)
    df["security_risk"] = np.where(df["OnlineSecurity"] == "No", 1, 0)
    df["backup_risk"] = np.where(df["OnlineBackup"] == "No", 1, 0)

    df["contract_risk"] = df["Contract"].map(
        {
            "Month-to-month": 2,
            "One year": 1,
            "Two year": 0,
        }
    ).fillna(0).astype(int)

    df["payment_risk"] = np.where(df["PaymentMethod"] == "Electronic check", 1, 0)

    max_tenure = max(df["tenure"].max(), 1)
    max_inactivity = max(df["days_since_last_activity"].max(), 1)

    df["engagement_score"] = (
        (df["tenure"] / max_tenure) * 0.4
        + (1 - (df["days_since_last_activity"] / max_inactivity)) * 0.6
    )

    return df


def create_label(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["churn_label"] = (
        (df["is_cancelled"] == 1) | (df["days_since_last_activity"] > 30)
    ).astype(int)

    return df


def select_output_columns(df: pd.DataFrame) -> pd.DataFrame:
    selected_columns = [
        "customer_id",
        "gender",
        "SeniorCitizen",
        "Partner",
        "Dependents",
        "tenure",
        "PhoneService",
        "MultipleLines",
        "InternetService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "Contract",
        "PaperlessBilling",
        "PaymentMethod",
        "MonthlyCharges",
        "TotalCharges",
        "current_date",
        "last_activity_date",
        "days_since_last_activity",
        "is_cancelled",
        "support_risk",
        "security_risk",
        "backup_risk",
        "contract_risk",
        "payment_risk",
        "engagement_score",
        "churn_label",
    ]
    return df[selected_columns].copy()


def save_data(df: pd.DataFrame) -> None:
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Processed training data saved to: {OUTPUT_PATH}")
    print(f"Shape: {df.shape}")
    print(df.head())


def main() -> None:
    df = load_data()
    df = clean_data(df)
    df = create_simulated_system_fields(df)
    df = create_business_features(df)
    df = create_label(df)
    df = select_output_columns(df)
    save_data(df)


if __name__ == "__main__":
    main()