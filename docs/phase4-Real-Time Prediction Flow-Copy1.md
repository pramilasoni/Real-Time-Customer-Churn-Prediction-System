# Phase 4 — Real-Time Prediction Flow

## Purpose

The real-time prediction pipeline enables immediate churn risk assessment when important customer events occur. This allows the system to trigger timely retention actions.


+-------------------+
| Event Trigger     |
| (Payment / Usage) |
+---------+---------+
          |
          v
+-------------------+
| Event Input       |
| (API / JSON)      |
+---------+---------+
          |
          v
+-------------------+
| Feature Lookup    |
| / Real-Time       |
| Feature Pipeline  |
+---------+---------+
          |
          v
+-------------------+
| FastAPI Inference |
| Load Model        |
+---------+---------+
          |
          v
+-------------------+
| Prediction        |
| (Probability +    |
| Risk Level)       |
+---------+---------+
          |
          v
+-------------------+
| Action Trigger    |
| (Alert / CRM)     |
+---------+---------+
          |
          v
+-------------------+
| Predictions Store |
+-------------------+

## Trigger

The flow is triggered by customer events such as:
- failed payment
- usage drop
- refund request
- negative support interaction

## Inputs

- event data (customer_id, event type)
- latest customer features
- trained model

## Step-by-Step Flow

1. Event occurs and is received by the system  
2. Customer context and features are fetched  
3. FastAPI inference service is called  
4. Model generates churn prediction  
5. Risk level is assigned  
6. Business action is triggered  
7. Prediction is stored  

## Outputs

- churn probability  
- risk level  
- prediction timestamp  

## Business Value

- enables immediate response to high-risk events  
- improves retention effectiveness  
- reduces delay between behavior change and intervention  

## Simplifications for This Project

- events are simulated via API calls  
- feature lookup is simplified  
- actions are logged instead of fully automated workflows  