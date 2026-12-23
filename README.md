
# Petroleum Machine Learning

## Project Overview

A machine learning system designed to demonstrate
petroleum engineering data analysis and predictive
modeling using Python and Scikit-learn.

## Institution

Bayero University Kano (BUK)

## Department

Petroleum Engineering

## Programming Language

Python

## Version

1.0.0

## Machine Learning Components

1. Oil Production Prediction
   - Random Forest Regression
   - MAE, RMSE and R² evaluation

2. Drilling Failure Classification
   - Random Forest Classification
   - Accuracy, precision, recall and F1-score

3. Well Performance Clustering
   - K-Means clustering
   - StandardScaler preprocessing

## Dataset

500 synthetic petroleum engineering records.

Features include:
- Well Depth
- Reservoir Pressure
- Permeability
- Porosity
- Water Cut
- Mud Weight
- RPM
- WOB
- Oil Rate
- Drilling Failure

## Model Results

| Model | Result |
|---|---:|
| Oil Prediction R² | 91.49% |
| Failure Classification Accuracy | 95% |
| Well Clusters | 3 |
| Automated Tests | 3 Passed |

## Project Structure

```text
petroleum-machine-learning/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── reports/
│   └── figures/
├── src/
├── tests/
├── main.py
├── requirements.txt
├── USER_MANUAL.md
├── README.md
└── LICENSE
```

## User Manual

For complete installation, operation, model usage, troubleshooting, and verification instructions, see [`USER_MANUAL.md`](USER_MANUAL.md).
