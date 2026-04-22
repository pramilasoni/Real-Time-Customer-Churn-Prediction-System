# Phase 5 — Training Flow

## Purpose

The training pipeline builds and updates the churn prediction model using historical customer data. Its goal is to learn churn patterns and produce an approved model that can be used by both batch and real-time inference flows.
+-------------------+
| Historical Data   |
| Profile / Usage / |
| Payments / Support|
+---------+---------+
          |
          v
+-------------------+
| Label Creation    |
| Churn in 14 Days  |
+---------+---------+
          |
          v
+-------------------+
| Training Feature  |
| Pipeline          |
+---------+---------+
          |
          v
+-------------------+
| Train / Validate  |
| Model             |
+---------+---------+
          |
          v
+-------------------+
| Evaluate Model    |
+---------+---------+
          |
          v
+-------------------+
| Model Registry /  |
| Saved Model       |
+---------+---------+
          |
          v
+-------------------+
| Used by Batch and |
| Real-Time Inference|
+-------------------+
## Trigger

The training flow runs periodically, such as weekly, or whenever sufficient new historical data is available.

## Inputs

- historical customer profile data  
- historical usage/activity data  
- transaction/payment history  
- support interaction history  

## Label Definition

A customer is labeled as churned if they:
- cancel their subscription, or  
- remain inactive for 30 consecutive days  

The model predicts whether churn will occur within the next 14 days.

## Step-by-Step Flow

1. Historical customer data is collected  
2. Labels are created based on churn definition and prediction window  
3. Training features are generated  
4. Data is split into train and validation/test sets  
5. Model is trained  
6. Model performance is evaluated  
7. Approved model is saved or registered  
8. Latest approved model is made available to batch and real-time inference systems  

## Outputs

- trained model artifact  
- model version  
- evaluation results  

## Business Value

- keeps the churn model up to date  
- allows the system to adapt to changing customer behavior  
- provides a validated model for inference workflows  

## Simplifications for This Project

- training is triggered manually or through simple scheduling  
- a local model file is used instead of a full model registry  
- evaluation is based on standard classification metrics  