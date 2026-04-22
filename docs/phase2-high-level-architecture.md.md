# Phase 2 — High-Level Architecture

## Overview

The Real-Time Customer Churn Prediction System is designed to support both batch and real-time inference. The architecture includes data sources, feature processing, model training, model serving, prediction storage, and downstream business consumers.

The system supports three major flows:
- model training flow
- batch prediction flow
- real-time prediction flow

## High-Level Architecture

                   +----------------------+
                   |     Data Sources     |
                   |----------------------|
                   | Customer Profile DB  |
                   | Usage / Activity Log |
                   | Payments / Orders    |
                   | Support / CRM Data   |
                   +----------+-----------+
                              |
                              v
                +-----------------------------+
                |        Feature Layer        |
                |-----------------------------|
                | Batch Feature Pipeline      |
                | Real-Time Feature Pipeline  |
                | Feature Store               |
                +------+------+---------------+
                       |      |
          -------------+      +----------------
          |                                   |
          v                                   v
+----------------------+          +--------------------------+
| Model Training Flow  |          | Real-Time Inference API |
|----------------------|          |--------------------------|
| Train / Validate     |          | FastAPI Service         |
| Register Model       |          | Load Trained Model      |
+----------+-----------+          +------------+-------------+
           |                                   ^
           v                                   |
   +------------------+                        |
   | Model Registry / |------------------------+
   | Saved Model      |
   +--------+---------+
            |
            v
   +----------------------+
   | Batch Scoring Job    |
   |----------------------|
   | Score All Customers  |
   +----------+-----------+
              |
              v
   +----------------------+
   | Predictions Storage  |
   |----------------------|
   | Batch Predictions    |
   | Real-Time Predictions|
   +----------+-----------+
              |
              v
   +----------------------+
   | Business Consumers   |
   |----------------------|
   | Dashboard            |
   | CRM / Campaign Tool  |
   | Alerts / Retention   |
   +----------------------+

## Core Components
### Data Sources
Customer data is collected from multiple systems including profile data, usage logs, transaction events, and support interactions. These provide the raw signals required for churn prediction.

### Data Processing and Feature Layer
This layer transforms raw data into ML-ready features. It supports both batch aggregation and real-time feature updates.

### Model Training Flow
Historical data is used to train and validate the churn model. The trained model is saved and reused for both batch and real-time inference.

### Batch Scoring Job
A scheduled job scores all active customers using the latest features. Results are stored for dashboards and campaign use.

### Real-Time Inference API
A FastAPI-based service handles event-driven predictions for individual customers.

### Predictions Storage
Stores both batch and real-time predictions for downstream systems.

### Business Consumers
Dashboards, CRM tools, and alert systems consume predictions for business actions.


## Architectural Flows

### Training Flow
Historical data → feature engineering → model training → model saved

### Batch Prediction Flow
Aggregated data → batch scoring → predictions stored → dashboards/campaigns

### Real-Time Prediction Flow
Event → feature lookup → FastAPI → prediction → alert/action
