# Phase 6 — Implementation Plan

## Overview

This phase outlines the step-by-step plan to move from system design to a working machine learning system.

The implementation is structured to progressively build core components, starting from data preparation to real-time inference and system upgrades.

---

## Step 1 — Data Preparation

- Load raw churn dataset (Kaggle Telco dataset)
- Clean and preprocess data
- Generate features such as:
  - days_since_last_activity
  - engagement_score
  - risk indicators
- Create churn label based on:
  - cancellation OR inactivity

Output:
- `data/processed/training_data.csv`

---

## Step 2 — Model Training

- Split data into train/test
- Apply feature encoding (one-hot encoding)
- Train classification model (RandomForest)
- Save:
  - trained model (`.pkl`)
  - feature schema (`model_columns.json`)

---

## Step 3 — Batch Prediction Pipeline

- Load processed dataset
- Apply feature pipeline
- Load trained model
- Predict churn probability for all customers
- Assign risk levels
- Store results in:data/processed/batch_predictions.csv


---

## Step 4 — Real-Time Prediction API

- Build FastAPI service
- Accept customer data as input
- Apply same feature pipeline
- Predict churn probability
- Return response
- Store predictions in:data/processed/realtime_predictions.csv


---

## Step 5 — Event Simulation

- Create event simulator script
- Simulate real-world triggers
- Send customer data to API
- Validate end-to-end real-time flow

---

## Step 6 — Feature Pipeline Refactoring

- Move preprocessing logic into shared module
- Ensure consistency across:
  - training
  - batch
  - real-time
- Reduce duplication and improve maintainability

---

## Step 7 — Model Versioning

- Introduce model versioning (v1, v2, v3…)
- Save models with versioned filenames
- Maintain metadata file:
  - model version
  - training date
  - model file reference
- Enable dynamic model loading

---

## Step 8 — Retraining Pipeline

- Create retraining script
- Automate:
  - data preparation
  - model training
- Generate new model versions
- Update active model via metadata

---

## Key Design Principles

- Separation of concerns (training, batch, real-time)
- Reusable feature pipeline
- Consistent feature schema
- Version-controlled models
- Scalable and modular design

---

## Future Enhancements

- Automated retraining scheduling
- Model performance monitoring
- Drift detection
- Feature store integration
- Cloud deployment
