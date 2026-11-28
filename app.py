
import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("crop_model (2).pkl")

# Website title
st.title("🌱 Crop Recommendation System")

st.write(
    "Enter your soil and weather details "
    "to find the most suitable crop."
)

# Input fields
N = st.number_input("Nitrogen", min_value=0.0, value=50.0)
P = st.number_input("Phosphorus", min_value=0.0, value=50.0)
K = st.number_input("Potassium", min_value=0.0, value=50.0)
temperature = st.number_input("Temperature", value=25.0)
humidity = st.number_input("Humidity", value=70.0)
ph = st.number_input("Soil pH", value=6.5)
rainfall = st.number_input("Rainfall", value=100.0)

# Prediction button
if st.button("Recommend Crop"):
    input_data = pd.DataFrame([[
        N, P, K, temperature,
        humidity, ph, rainfall
    ]], columns=[
        'N', 'P', 'K', 'temperature',
        'humidity', 'ph', 'rainfall'
    ])

    prediction = model.predict(input_data)

    st.success("Recommended Crop: " + str(prediction[0]))
