import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = BASE_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

import pandas as pd
import pickle
import json
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from features.feature_pipeline import prepare_features

# -----------------------------
# LOAD PROCESSED DATA
# -----------------------------
DATA_PATH = "data/processed/training_data.csv"
BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "churn_model.pkl"
COLUMNS_PATH = BASE_DIR / "models" / "model_columns.json"
METADATA_PATH = BASE_DIR / "models" / "model_metadata.json"

df = pd.read_csv(DATA_PATH)

def load_metadata(path):
    if path.exists():
        with open(path, "r") as f:
            return json.load(f)
    return None
    
# -----------------------------
# PREPARE TARGET
# -----------------------------
y = df["churn_label"]
X = df.drop(["churn_label", "customer_id", "current_date", "last_activity_date"], axis=1)

# -----------------------------
# ENCODE CATEGORICAL VARIABLES
# -----------------------------

X = prepare_features(X, training=True)

training_columns = X.columns.tolist()

# -----------------------------
# TRAIN TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# TRAIN MODEL
# -----------------------------
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

metadata = load_metadata(METADATA_PATH)

if metadata:
    current_version = metadata["model_version"]
    version_number = int(current_version.replace("v", "")) + 1
else:
    version_number = 1

new_version = f"v{version_number}"
# -----------------------------
# SAVE MODEL
# -----------------------------
MODEL_PATH = "models/churn_model.pkl"

model_filename = f"churn_model_{new_version}.pkl"
model_path = BASE_DIR / "models" / model_filename

with open(model_path, "wb") as f:
    pickle.dump(model, f)
    

with open(COLUMNS_PATH, "w") as f:
    json.dump(X.columns.tolist(), f)

metadata = {
    "model_version": new_version,
    "model_name": "customer_churn_random_forest",
    "model_file": model_filename,
    "trained_on": str(pd.Timestamp.today().date()),
    "target_column": "churn_label"
}

with open(METADATA_PATH, "w") as f:
    json.dump(metadata, f, indent=2)


print("Model trained and saved successfully!")
print(f"Model metadata saved to: {METADATA_PATH}")

print("Training columns saved successfully!")

print("Model trained and saved successfully!")