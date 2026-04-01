import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load Pipeline

pipeline = joblib.load("car_price_pipeline.pkl")


# UI

st.set_page_config(page_title="Ford Cars Price Predictor", layout="centered")

st.title("🚗 Ford Cars Price Predictor")
st.markdown("Enter car details to estimate the price")


# Inputs

year = st.number_input("Year", min_value=1990, max_value=2024, value=2018)
mileage = st.number_input("Mileage", min_value=0, max_value=300000, value=50000)
tax = st.number_input("Tax", min_value=0, max_value=500, value=150)
mpg = st.number_input("MPG", min_value=0.0, max_value=150.0, value=50.0)
engine_size = st.number_input("Engine Size", min_value=0.5, max_value=6.0, value=1.5)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic", "Semi-Auto"]
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "Hybrid", "Electric", "Other"]
)

model = st.selectbox(
    "Model",
    [
        "Fiesta", "Focus", "Mustang", "Mondeo", "Kuga", "Puma",
        "EcoSport", "C-MAX", "S-MAX", "Galaxy", "Edge",
        "Ka+", "KA", "Fusion", "Ranger", "Streetka",
        "Tourneo Connect", "Tourneo Custom", "Transit Tourneo",
        "Grand C-MAX", "Grand Tourneo Connect", "Escort"
    ]
)


# Prediction

if st.button("Predict Price 💰"):

    # Create input DataFrame (RAW data)
    input_data = pd.DataFrame([{
        'model': model,
        'year': year,
        'transmission': transmission,
        'mileage': mileage,
        'fuelType': fuel_type,
        'tax': tax,
        'mpg': mpg,
        'engineSize': engine_size
    }])

    # Predict (log scale)
    prediction_log = pipeline.predict(input_data)

    # Convert back
    prediction = np.expm1(prediction_log)

    st.success(f"💰 Estimated Price: £{int(prediction[0]):,}")