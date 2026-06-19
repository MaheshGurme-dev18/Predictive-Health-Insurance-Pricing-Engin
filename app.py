import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Insurance Charges Prediction")

st.title("Insurance Charges Prediction")

# -----------------------------
# Load trained model & scaler
# -----------------------------
model = joblib.load("model.joblib")
scaler = joblib.load("scaler.joblib")

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("Enter Details")

age = st.sidebar.slider("Age", 18, 65, 30)
sex = st.sidebar.selectbox("Sex", ["Male", "Female"])
bmi = st.sidebar.slider("BMI", 10.0, 50.0, 25.0)
children = st.sidebar.slider("Children", 0, 5, 0)
smoker = st.sidebar.selectbox("Smoker", ["Yes", "No"])

# -----------------------------
# Encoding (same as training)
# -----------------------------
sex_val = 0 if sex == "Male" else 1
smoker_val = 1 if smoker == "Yes" else 0

input_df = pd.DataFrame({
    "age": [age],
    "sex": [sex_val],
    "bmi": [bmi],
    "children": [children],
    "smoker": [smoker_val]
})

# -----------------------------
# Prediction
# -----------------------------
input_scaled = scaler.transform(input_df)

if st.button("Predict Insurance Charges"):
    prediction = model.predict(input_scaled)
    st.success(f"Estimated Insurance Charges: ₹ {prediction[0]:,.2f}")
