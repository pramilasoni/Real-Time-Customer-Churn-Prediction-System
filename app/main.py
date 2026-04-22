import sys
from pathlib import Path
import pandas as pd
import pickle
import json
from fastapi import FastAPI

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from features.feature_pipeline import prepare_features

app = FastAPI()

COLUMNS_PATH = BASE_DIR / "models" / "model_columns.json"
METADATA_PATH = BASE_DIR / "models" / "model_metadata.json"


def assign_risk_level(prob: float) -> str:
    if prob >= 0.7:
        return "high"
    elif prob >= 0.3:
        return "medium"
    return "low"


def load_training_columns():
    with open(COLUMNS_PATH, "r") as f:
        return json.load(f)


def load_model():
    with open(METADATA_PATH, "r") as f:
        metadata = json.load(f)

    model_file = metadata["model_file"]
    model_path = BASE_DIR / "models" / model_file

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    return model, metadata


model, model_metadata = load_model()
training_columns = load_training_columns()


@app.get("/")
def home():
    return {"message": "Real-Time Customer Churn Prediction API is running"}


@app.post("/predict")
def predict(payload: dict):
    df = pd.DataFrame([payload])

    df = prepare_features(df)

    churn_probability = model.predict_proba(df)[:, 1][0]
    risk_level = assign_risk_level(churn_probability)

    output = pd.DataFrame([{
        "customer_id": payload.get("customer_id", "unknown"),
        "prediction_type": "realtime",
        "churn_probability": float(churn_probability),
        "risk_level": risk_level,
        "model_version": model_metadata["model_version"],
        "prediction_timestamp": pd.Timestamp.now()
    }])

    save_path = BASE_DIR / "data" / "processed" / "realtime_predictions.csv"

    if save_path.exists():
        output.to_csv(save_path, mode="a", header=False, index=False)
    else:
        output.to_csv(save_path, index=False)

    return {
        "churn_probability": float(churn_probability),
        "risk_level": risk_level,
        "model_version": model_metadata["model_version"]
    }