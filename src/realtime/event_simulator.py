import pandas as pd
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "processed" / "training_data.csv"

API_URL = "http://127.0.0.1:8000/predict"


def load_sample_customer() -> dict:
    df = pd.read_csv(DATA_PATH)

    # Pick one customer row
    row = df.iloc[0].to_dict()

    # Optional: include customer_id in request so it is saved
    payload = {
        "customer_id": row.get("customer_id"),
        "gender": row.get("gender"),
        "SeniorCitizen": int(row.get("SeniorCitizen")),
        "Partner": row.get("Partner"),
        "Dependents": row.get("Dependents"),
        "tenure": int(row.get("tenure")),
        "PhoneService": row.get("PhoneService"),
        "MultipleLines": row.get("MultipleLines"),
        "InternetService": row.get("InternetService"),
        "OnlineSecurity": row.get("OnlineSecurity"),
        "OnlineBackup": row.get("OnlineBackup"),
        "DeviceProtection": row.get("DeviceProtection"),
        "TechSupport": row.get("TechSupport"),
        "StreamingTV": row.get("StreamingTV"),
        "StreamingMovies": row.get("StreamingMovies"),
        "Contract": row.get("Contract"),
        "PaperlessBilling": row.get("PaperlessBilling"),
        "PaymentMethod": row.get("PaymentMethod"),
        "MonthlyCharges": float(row.get("MonthlyCharges")),
        "TotalCharges": float(row.get("TotalCharges")),
        "days_since_last_activity": int(row.get("days_since_last_activity")),
        "is_cancelled": int(row.get("is_cancelled")),
        "support_risk": int(row.get("support_risk")),
        "security_risk": int(row.get("security_risk")),
        "backup_risk": int(row.get("backup_risk")),
        "contract_risk": int(row.get("contract_risk")),
        "payment_risk": int(row.get("payment_risk")),
        "engagement_score": float(row.get("engagement_score")),
    }

    return payload


def send_event(payload: dict):
    response = requests.post(API_URL, json=payload)
    print("Status Code:", response.status_code)
    print("Response:", response.json())


def main():
    payload = load_sample_customer()
    print("Sending payload for customer:", payload["customer_id"])
    send_event(payload)


if __name__ == "__main__":
    main()