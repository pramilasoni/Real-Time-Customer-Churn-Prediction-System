# Phase 3 — Batch Prediction Flow

## Purpose

The batch prediction pipeline scores all active customers on a scheduled basis (daily) to provide a complete view of churn risk across the customer base.

This supports dashboards, customer segmentation, and retention campaign planning.

+-------------------+
| Scheduler         |
| Daily Trigger     |
+---------+---------+
          |
          v
+-------------------+
| Data Sources      |
| Profile / Usage / |
| Payments / Support|
+---------+---------+
          |
          v
+-------------------+
| Batch Feature     |
| Pipeline          |
+---------+---------+
          |
          v
+-------------------+
| Load Saved Model  |
+---------+---------+
          |
          v
+-------------------+
| Batch Scoring     |
| All Active Users  |
+---------+---------+
          |
          v
+-------------------+
| Predictions Store |
+---------+---------+
          |
          v
+-------------------+
| Dashboard / CRM / |
| Campaign Users    |
+-------------------+

## Trigger

The batch pipeline is triggered daily by a scheduler.

## Inputs

* Latest customer profile data
* Usage/activity logs
* Transaction/payment data
* Support interactions
* Trained model artifact

## Step-by-Step Flow

1. Scheduler triggers the batch job
2. System reads latest data from source systems
3. Active customers are identified
4. Batch feature pipeline generates aggregated features
5. Trained model is loaded from model registry
6. Model scores all customers
7. Probabilities are mapped to risk levels
8. Predictions are stored in predictions storage
9. Results are consumed by business systems

## Outputs

* churn probability
* risk level
* prediction timestamp
* model version

## Business Value

* Provides daily churn risk visibility
* Enables customer segmentation
* Supports retention campaign planning

## Simplifications for This Project

* Batch job is simulated using Python scripts
* Data sources are represented using local datasets
* Predictions are stored in a local database or file system
