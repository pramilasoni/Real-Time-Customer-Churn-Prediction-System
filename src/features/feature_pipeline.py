import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
COLUMNS_PATH = BASE_DIR / "models" / "model_columns.json"


def prepare_features(df: pd.DataFrame, training: bool = False) -> pd.DataFrame:
    """
    Shared feature pipeline for:
    - training
    - batch scoring
    - real-time inference
    """

    df = df.copy()

    # Drop non-feature columns
    df = df.drop(
        columns=["churn_label", "customer_id", "current_date", "last_activity_date"],
        errors="ignore",
    )

    # One-hot encoding
    df = pd.get_dummies(df, drop_first=True)

    # If training → return directly
    if training:
        return df

    # If inference → align with training columns
    with open(COLUMNS_PATH, "r") as f:
        training_columns = json.load(f)

    df = df.reindex(columns=training_columns, fill_value=0)

    return df