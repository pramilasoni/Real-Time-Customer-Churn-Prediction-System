import pandas as pd
import pickle
import json
from pathlib import Path
from src.features.feature_pipeline import prepare_features

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "processed" / "training_data.csv"
MODEL_PATH = BASE_DIR / "models" / "churn_model.pkl"
COLUMNS_PATH = BASE_DIR / "models" / "model_columns.json"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "batch_predictions.csv"
METADATA_PATH = BASE_DIR / "models" / "model_metadata.json"
METADATA_PATH = BASE_DIR / "models" / "model_metadata.json"

def assign_risk_level(prob: float) -> str:
    if prob >= 0.7:
        return "high"
    elif prob >= 0.3:
        return "medium"
    return "low"


def load_model_metadata() -> dict:
    with open(METADATA_PATH, "r") as f:
        return json.load(f)

        
def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


def prepare_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    scoring_df = df.copy()

    X = df.drop(
        columns=["churn_label", "customer_id", "current_date", "last_activity_date"],
        errors="ignore",
    )

    X = prepare_features(X)

    return scoring_df, X


def load_model():
    with open(METADATA_PATH, "r") as f:
        metadata = json.load(f)

    model_file = metadata["model_file"]
    model_path = BASE_DIR / "models" / model_file

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    return model, metadata


def score_batch(model, X: pd.DataFrame) -> list[float]:
    probabilities = model.predict_proba(X)[:, 1]
    return probabilities


def build_output(scoring_df: pd.DataFrame, probabilities, metadata: dict) -> pd.DataFrame:
    output = pd.DataFrame({
        "customer_id": scoring_df["customer_id"],
        "prediction_type": "batch",
        "churn_probability": probabilities,
    })

    output["risk_level"] = output["churn_probability"].apply(assign_risk_level)
    output["model_version"] = metadata["model_version"]
    output["prediction_timestamp"] = pd.Timestamp.now()

    return output


def save_predictions(output: pd.DataFrame) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(OUTPUT_PATH, index=False)
    print(f"Batch predictions saved to: {OUTPUT_PATH}")
    print(output.head())


def main() -> None:
   model, metadata = load_model()
    scoring_df, X = prepare_features(df)
    model = load_model()
    probabilities = score_batch(model, X)
    output = build_output(scoring_df, probabilities, metadata)
    save_predictions(output)


if __name__ == "__main__":
    main()
    metadata = load_model_metadata()