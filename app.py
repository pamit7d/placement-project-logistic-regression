import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Title
st.title("Placement Predictor")

# Inputs
iq = st.number_input(
    "Enter IQ",
    min_value=1,
    max_value=100,
    value=50
)

cgpa = st.number_input(
    "Enter CGPA",
    min_value=1.0,
    max_value=10.0,
    value=5.0,
    step=0.01
)

# Predict button
if st.button("Predict"):

    # Same feature order as training
    features = np.array([[cgpa, iq]])

    # SCALE INPUT
    scaled_features = scaler.transform(features)

    prediction = model.predict(scaled_features)[0]

    probability = model.predict_proba(scaled_features)[0][1]

    if prediction == 1:
        st.success("Placement Will Happen")

    else:
        st.error("Placement Will NOT Happen")

    st.write(f"Placement Probability: {probability:.2f}")