import streamlit as st
import pandas as pd
import joblib
package = joblib.load("telecom_churn_model.joblib")
model = package["model"]
threshold = package["threshold"]
features = package["features"]
st.title("Telecom Customer Churn Prediction")
st.write("Enter customer details below to predict the likelihood of churn.")
customer_data = {}
for feature in features:
    if feature == "Complains":
        customer_data[feature] = st.selectbox(feature, [0, 1])
    elif feature == "Tariff Plan":
        customer_data[feature] = st.selectbox(feature, [1, 2])
    elif feature == "Age":
        customer_data[feature] = st.number_input(feature, min_value=15, max_value=100, value=30)
    else:
        customer_data[feature] = st.number_input(feature, min_value=0.0, value=0.0)
if st.button("Predict Churn"):
    input_df = pd.DataFrame([customer_data], columns=features)
    probability = model.predict_proba(input_df)[0][1]
    prediction = "Likely to Churn" if probability >= threshold else "Likely to Stay"
    st.subheader("Prediction Result")
    st.write(f"Churn probability: {probability:.2%}")
    st.write(f"Prediction: **{prediction}**")
