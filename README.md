# Financial Fraud Detection System

## Overview

This project is an end-to-end Machine Learning based Financial Fraud Detection System developed using Python, Scikit-learn, XGBoost, SHAP Explainable AI, and Streamlit.

The system analyzes financial transaction patterns and predicts whether a transaction is fraudulent or legitimate.

The project includes:

* Exploratory Data Analysis (EDA)
* Data preprocessing and scaling
* Multiple Machine Learning models
* Model comparison and evaluation
* Explainable AI using SHAP
* Feature importance analysis
* Streamlit deployment application
* Model serialization using Joblib

---

# Business Problem

Financial fraud is a major challenge in digital transactions. Fraudulent transactions are extremely rare compared to legitimate ones, making fraud detection a highly imbalanced classification problem.

The goal of this project is to:

* Detect fraudulent transactions accurately
* Minimize false negatives
* Compare multiple ML models
* Improve interpretability using Explainable AI
* Build a deployable fraud prediction application

---

# Dataset Information

Dataset Used:

* Credit Card Fraud Detection Dataset
* Source: Kaggle

Dataset Characteristics:

* Total Transactions: 284,807
* Fraudulent Transactions: 492
* Highly imbalanced dataset
* Features V1-V28 are PCA-transformed confidential features

Dataset Link:

[https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Note:
The dataset file is not included in this repository because it exceeds GitHub file size limitations.

Place the dataset inside:

```plaintext
/data
```

with filename:

```plaintext
creditcard.csv
```

---

# Technologies Used

## Programming Language

* Python

## Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* XGBoost
* SHAP
* Joblib
* Streamlit

---

# Project Structure

```plaintext
financial-fraud-detection-system/
│
├── app/
│   └── app.py
│
├── data/
│   └── creditcard.csv
│
├── models/
│   ├── fraud_detection_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── fraud_detection.ipynb
│
├── visuals/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Exploratory Data Analysis (EDA)

Performed analysis includes:

* Fraud vs Legitimate transaction distribution
* Transaction amount distribution
* Correlation heatmaps
* Feature correlation with fraud
* Boxplots for fraud comparison
* Feature importance visualization

Key Findings:

* Fraudulent transactions represent a very small percentage of the dataset
* Features V17, V14, V12, and V10 showed strong relationships with fraud
* Transaction amount alone was not a strong fraud predictor

---

# Machine Learning Models Used

## 1. Logistic Regression

Used as a baseline linear classification model.

## 2. Random Forest Classifier

Ensemble learning model that achieved the best overall performance.

## 3. XGBoost Classifier

Gradient boosting model used for advanced fraud detection comparison.

---

# Model Evaluation Metrics

The following evaluation metrics were used:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score
* Confusion Matrix

---

# Best Performing Model

## Random Forest Classifier

Performance:

* Accuracy: 99.96%
* Precision: 94%
* Recall: 82%
* F1 Score: 87%
* ROC-AUC: 96%

Random Forest achieved the best balance between fraud detection capability and false positive control.

---

# Explainable AI with SHAP

SHAP (SHapley Additive exPlanations) was used to improve model interpretability.

SHAP analysis helped identify:

* Most influential fraud-related features
* Feature contribution toward fraud prediction
* Model decision transparency

Important SHAP Features:

* V17
* V14
* V12
* V10

---

# Feature Importance Analysis

Feature importance analysis using Random Forest identified:

| Feature | Importance |
| ------- | ---------- |
| V17     | Highest    |
| V14     | High       |
| V12     | High       |
| V10     | Moderate   |
| V16     | Moderate   |

These findings aligned consistently with:

* Correlation analysis
* SHAP explainability
* Random Forest feature importance

---

# Streamlit Application

A Streamlit web application was developed for real-time fraud prediction.

Features:

* Interactive UI
* Real-time fraud prediction
* Fraud probability output
* Model integration with saved Random Forest classifier

---

# Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/Sushanth1303/financial-fraud-detection-system.git
```

## 2. Navigate To Project Folder

```bash
cd financial-fraud-detection-system
```

## 3. Create Virtual Environment

### Windows PowerShell

```powershell
python -m venv venv
```

## 4. Activate Virtual Environment

### PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Git Bash

```bash
source venv/Scripts/activate
```

---

# Install Required Libraries

```bash
pip install -r requirements.txt
```

---

# Run Jupyter Notebook

```bash
jupyter notebook
```

Open:

```plaintext
notebooks/fraud_detection.ipynb
```

---

# Run Streamlit Application

Navigate to app folder:

```bash
cd app
```

Run Streamlit:

```bash
python -m streamlit run app.py
```

The application will open in your browser automatically.

---

# Model Files

Saved models are located in:

```plaintext
models/
```

Files:

* fraud_detection_model.pkl
* scaler.pkl

---

# Future Improvements

Possible future enhancements:

* Hyperparameter tuning
* Real-time API deployment
* Deep learning fraud detection
* Docker containerization
* Cloud deployment
* Automated monitoring pipeline
* Real-time transaction streaming

---

# Skills Demonstrated

This project demonstrates:

* Data Analysis
* Exploratory Data Analysis
* Machine Learning
* Ensemble Learning
* Explainable AI
* Fraud Analytics
* Model Evaluation
* Streamlit Deployment
* Python Development
* GitHub Project Management

---

# Author

## Sushanth Reddy Velumula

* MSc Data Science & Artificial Intelligence
* University of Liverpool
* Hyderabad, India

LinkedIn:

[https://www.linkedin.com/in/vsushanthreddy](https://www.linkedin.com/in/vsushanthreddy)

GitHub:

[https://github.com/Sushanth1303](https://github.com/Sushanth1303)
