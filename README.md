# Real-Time Customer Churn Prediction System

## Overview

This project demonstrates an end-to-end Machine Learning system for customer churn prediction, combining batch and real-time inference pipelines.

It simulates production-like behavior by integrating:

- model training on historical data  
- batch scoring for all customers  
- real-time prediction via API  
- event-driven prediction simulation  

The system is designed to bridge the gap between machine learning models and real-world system design.

## Key Features

- End-to-end ML system (training → batch → real-time)  
- Feature engineering and custom churn definition  
- Batch scoring pipeline for full customer base  
- Real-time prediction API using FastAPI  
- Event-driven simulation for real-time use cases  
- Consistent feature schema between training and inference  
- Prediction storage for both batch and real-time flows  

## 1. Problem Statement

The goal of this system is to proactively identify customers who are at risk of churning using both historical behavior and real-time activity signals.

By predicting churn risk early, the system enables business teams to take timely retention actions such as personalized offers, engagement campaigns, or customer support interventions.

The system supports both batch and real-time predictions to ensure that churn risk is continuously monitored and updated based on the latest customer behavior.

## 2. Churn Definition

A customer is considered churned if:

* they cancel their subscription, or
* they remain inactive (no meaningful usage) for 30 consecutive days.

Activity is defined as any meaningful interaction such as login, session activity, or feature usage.

The system predicts churn risk within the next 14 days to allow proactive intervention.

## 3. Use Cases

### Batch Prediction

Daily scoring of all active customers for dashboards, segmentation, and campaign planning.

### Real-Time Prediction

Event-driven scoring when important events occur (e.g., failed payment, usage drop, refund, complaint).

### Business Value

Batch provides full visibility, while real-time enables immediate response.

## 4. Inputs and Outputs

### Inputs

* Customer profile data
* Usage/activity data
* Transaction/payment data
* Support/feedback data
* Derived features

### Outputs

* churn probability
* risk level
* prediction timestamp
* model version
* optional explanation signals

## 5. Business Actions

* High risk → retention offers / alerts
* Medium risk → campaign targeting
* Low risk → monitoring

Batch supports planning; real-time enables immediate action.

## 6. System Architecture

The system is designed with three main pipelines:

- **Training Pipeline** → builds and updates the churn model  
- **Batch Pipeline** → scores all customers periodically  
- **Real-Time Pipeline** → scores individual customers on events  

Detailed architecture and flows are documented in:

- docs/phase1-system-thinking.md  
- docs/phase2-high-level-architecture.md  
- docs/phase3-batch-prediction-flow.md  
- docs/phase4-real-time-flow.md  
- docs/phase5-training-flow.md  
- docs/phase6-implementation-plan.md  

## 7. Tech Stack

* Python, Pandas, Scikit-learn
* FastAPI (real-time inference)
* SQLite / PostgreSQL
* Docker (optional)

## 8. Project Structure

```
app/
src/
data/
models/
notebooks/
docs/
README.md
```
## 9. How to Run

### Step 1 — Add raw dataset

Download the Kaggle Telco Customer Churn dataset and place it in: data/raw/

### Step 2 — Prepare training data
python src/training/prepare_training_data.py

### Step 3 — Train model
python src/training/train_model.py
This will generate:
- `models/churn_model.pkl`
- `models/model_columns.json`
### Step 4 — Run batch scoring
python src/batch/batch_score.py .This will generate: data/processed/batch_predictions.csv
### Step 5 — Start real-time API 
uvicorn app.main:app --reload
Open Swagger UI:http://127.0.0.1:8000/docs
### Step 6 — Simulate real-time event

In a new terminal: python src/realtime/event_simulator.py
This will:
- send a request to the API  
- generate prediction  
- save result in: data/processed/realtime_predictions.csv

## 10. Outputs

The system generates the following outputs: data/processed/training_data.csv

### Processed Dataset
Contains:
- engineered features  
- simulated activity fields  
- churn label  

### Batch Predictions

data/processed/batch_predictions.csv
Contains:
- customer_id  
- churn_probability  
- risk_level  
- prediction_timestamp  
- model_version  

### Real-Time Predictions

data/processed/realtime_predictions.csv
Contains:
- customer_id  
- churn_probability  
- risk_level  
- prediction_timestamp  
- model_version  
- prediction_type = realtime  
