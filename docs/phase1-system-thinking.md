# Phase 1 — System Thinking

## 1. Problem Statement

The goal of this system is to proactively identify customers who are at risk of churning using both historical data and real-time behavioral signals.

The system is designed to support business teams such as retention, CRM, and customer success by enabling early intervention strategies, including personalized offers, engagement campaigns, and proactive support.

Unlike traditional ML models that operate only in batch mode, this system supports both batch and real-time prediction flows to ensure that churn risk is continuously monitored and updated.


## 2. Churn Definition

A customer is considered churned if:
- they cancel their subscription, or  
- they remain inactive for 30 consecutive days.

Activity is defined as any meaningful interaction with the platform, including:
- login events
- session activity
- feature usage

This definition captures both:
- explicit churn (cancellation)
- implicit churn (behavioral inactivity)


## 3. Prediction Window

The system predicts the probability of churn within the next 14 days.

This forward-looking prediction window ensures that churn predictions are actionable and allow sufficient time for business intervention before the customer is considered churned.


## 4. Batch vs Real-Time Use Cases

### Batch Prediction

The system performs daily batch scoring of all active customers using aggregated historical data.

This supports:
- churn dashboards
- customer segmentation
- retention campaign planning
- full population risk analysis


### Real-Time Prediction

The system performs event-driven churn scoring when important customer events occur.

Example trigger events:
- failed payment
- sudden drop in usage
- refund request
- negative support interaction

This allows churn risk to be updated immediately and enables faster business response.


### Why Both Modes Are Needed

Batch processing provides full visibility across the customer base, while real-time processing provides speed and responsiveness. Together, they create a more effective churn prediction system.


## 5. System Inputs

The system uses multiple categories of input data:

### Customer Profile
- customer_id
- account age
- subscription type
- region

### Behavioral Data
- login activity
- session frequency
- feature usage

### Transaction Data
- purchases
- failed payments
- refunds

### Support Data
- support tickets
- complaints

### Derived Features
- days since last activity
- usage trends
- engagement signals


## 6. System Outputs

The system generates the following outputs:

- churn probability score
- risk level (high / medium / low)
- prediction timestamp
- model version
- optional explanation signals (reason codes)

These outputs are designed to be consumed by downstream systems such as dashboards, CRM tools, and alerting systems.


## 7. Business Actions

The system supports different actions based on churn risk:

- High risk:
  - trigger retention offers
  - notify customer success teams

- Medium risk:
  - include in engagement campaigns

- Low risk:
  - continue monitoring


Batch predictions are used for reporting and campaign planning, while real-time predictions enable immediate response to critical events.


## 8. Key Assumptions

- Customer activity data is available through logs and event tracking
- Data can be processed both in batch and near real-time
- Retention actions can be triggered based on churn risk thresholds
- The system uses a simplified architecture suitable for a portfolio project, while representing real-world design patterns


