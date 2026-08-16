import streamlit as st
import pandas as pd
import numpy as np
import joblib

# -----------------------------
# Load trained model and features
# -----------------------------
model = joblib.load("bengaluru_house_price_final_model.pkl")
feature_columns = joblib.load("final_feature_columns.pkl")

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Bengaluru House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Bengaluru House Price Prediction")
st.write("Enter the house details below to estimate the property price.")

# -----------------------------
# User inputs
# -----------------------------
location = st.text_input(
    "Location",
    value="Whitefield"
)

total_sqft = st.number_input(
    "Total Area (sqft)",
    min_value=300.0,
    value=1500.0,
    step=50.0
)

bhk = st.number_input(
    "BHK",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

bath = st.number_input(
    "Bathrooms",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

balcony = st.number_input(
    "Balcony",
    min_value=0,
    max_value=5,
    value=1,
    step=1
)

area_type = st.selectbox(
    "Area Type",
    [
        "Super built-up  Area",
        "Built-up  Area",
        "Plot  Area",
        "Carpet  Area"
    ]
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔮 Predict House Price"):

    # Create empty input with exactly the same features
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns
    )

    # Numerical features
    input_data["total_sqft"] = total_sqft
    input_data["bath"] = bath
    input_data["balcony"] = balcony
    input_data["bhk"] = bhk

    # Derived feature
    input_data["sqft_per_bhk"] = total_sqft / bhk

    # Area type
    area_column = "area_type_" + area_type

    if area_column in input_data.columns:
        input_data[area_column] = 1

    # Location
    location_column = "location_" + location

    if location_column in input_data.columns:
        input_data[location_column] = 1
    else:
        st.warning(
            "Location not found in the training data. "
            "The model will use the available features."
        )

    # Predict log price
    log_prediction = model.predict(input_data)

    # Convert log prediction back to price
    predicted_price = np.expm1(log_prediction)[0]

    # Display result
    st.success(
        f"Estimated House Price: ₹{predicted_price:.2f} Lakhs"
    )

    st.info(
        f"Approximately ₹{predicted_price * 100000:,.0f}"
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("AI-Based Bengaluru House Price Prediction")