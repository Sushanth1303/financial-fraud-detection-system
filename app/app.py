import os
import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load model and scaler
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(base_dir, 'models', 'fraud_detection_model.pkl')
scaler_path = os.path.join(base_dir, 'models', 'scaler.pkl')

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# App title
st.title("Financial Fraud Detection System")

st.write("Enter transaction details to predict fraud.")

# Input fields
time = st.number_input("Time", value=0.0)
amount = st.number_input("Transaction Amount", value=0.0)

# PCA Features
features = {}

for i in range(1, 29):
    features[f'V{i}'] = st.number_input(f'V{i}', value=0.0)

# Predict button
if st.button("Predict Fraud"):

    # Create input dataframe
    input_data = {
        'Time': time,
        **features,
        'Amount': amount
    }

    input_df = pd.DataFrame([input_data])

    # Scale Amount
    input_df['Amount'] = scaler.transform(input_df[['Amount']])

    # Prediction
    prediction = model.predict(input_df)[0]

    # Probability
    probability = model.predict_proba(input_df)[0][1]

    # Output
    if prediction == 1:
        st.error(f"Fraud Detected! Probability: {probability:.2%}")
    else:
        st.success(f"Legitimate Transaction. Probability of Fraud: {probability:.2%}")