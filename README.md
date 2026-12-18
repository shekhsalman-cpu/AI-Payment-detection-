# AI-Based Real-Time Payment Fraud Detection and Risk Scoring System

## 1. Project Overview

Educational prototype that scores simulated payments for fraud risk and flags high-risk ones.

## 2. Problem Statement

Fixed rules may miss changing transaction patterns.

## 3. Objectives

Prepare data, compare two models, score risk, serve an API, raise alerts, show a dashboard.

## 4. Technologies Used

Python, pandas, scikit-learn, FastAPI, SQLite, Streamlit, pytest.

## 5. Dataset

Synthetic. 20,050 rows, 20,000 after removing 50 duplicates, 344 fraud (1.72%), 200 missing amounts.

## 6. Features

amount, hour_sin, hour_cos, is_new_device, transactions_last_hour, location_changed, previous_failed_attempts.

## 7. Machine Learning Models

Logistic Regression (selected) and Random Forest, balanced class weights, stratified 80/20 split.

## 8. Model Evaluation

Logistic Regression: precision 0.044, recall 0.652, F1 0.083, average precision 0.115. Random Forest: 0.066, 0.058, 0.062, 0.051.

## 9. Risk Scoring

0-29 LOW allow, 30-69 MEDIUM verify, 70-100 HIGH review. Prototype thresholds.

## 10. API

GET /health and POST /predict.

## 11. Database

SQLite tables for transactions and alerts. Same ID with same details returns the stored result; different details give 409.

## 12. Dashboard

Streamlit form, totals, transaction history and open alerts.

## 13. Testing

17 pytest tests passed.

## 14. Limitations

Synthetic data, low precision, models compared on the test split, no authentication or load testing.

## 15. Future Enhancements

Real anonymized data, a validation split, calibration, access control, monitoring.

## 16. How to Run

`pip install -r requirements.txt`, `python -m src.generate_data`, `python -m src.train`, `python -m pytest`, `uvicorn src.api:app`, then `streamlit run app.py` in a second terminal.

## 17. Project Screenshots

To be added.
