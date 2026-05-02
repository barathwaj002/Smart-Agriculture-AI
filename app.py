import streamlit as st
import numpy as np
import pandas as pd
import joblib
import time
import matplotlib.pyplot as plt

# ---------------- LOAD MODEL ----------------
model = joblib.load("crop_model.pkl")

st.set_page_config(page_title="Smart Agriculture App", layout="wide")

st.title("🌱 Smart Agriculture Crop Recommendation System")
st.subheader("AI-based Crop, Profit & Multi-Crop Analysis")

# ---------------- INPUT ----------------
col1, col2 = st.columns(2)

with col1:
    N = st.number_input("Nitrogen (N)", 0, 200, 50)
    P = st.number_input("Phosphorus (P)", 0, 200, 50)
    K = st.number_input("Potassium (K)", 0, 200, 50)
    temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0)

with col2:
    humidity = st.number_input("Humidity (%)", 0.0, 100.0, 60.0)
    ph = st.number_input("pH", 0.0, 14.0, 6.5)
    rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)

st.markdown("---")



# ---------------- PROFIT DATA ----------------
crop_data = {
    "rice": {"yield": 3000, "price": 20, "cost": 30000},
    "maize": {"yield": 2500, "price": 18, "cost": 25000},
    "banana": {"yield": 4000, "price": 15, "cost": 35000},
    "mango": {"yield": 2000, "price": 40, "cost": 30000},
    "coffee": {"yield": 1800, "price": 50, "cost": 40000}
}

# ---------------- SESSION STATE ----------------
if "prediction" not in st.session_state:
    st.session_state.prediction = None

# ---------------- PREDICT BUTTON ----------------
if st.button("🚀 Predict Crop"):
    with st.spinner("Analyzing soil & climate conditions..."):
        time.sleep(2)

        input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                                  columns=['N','P','K','temperature','humidity','ph','rainfall'])

        prediction = model.predict(input_data)[0].strip().lower()

        # Fix dataset typo
        if prediction == "pomegranete":
            prediction = "pomegranate"

        st.session_state.prediction = prediction

# ---------------- OUTPUT ----------------
if st.session_state.prediction:

    prediction = st.session_state.prediction

    st.success(f"🌾 Recommended Crop: {prediction.upper()}")



    st.markdown("---")

    # ---------------- PROFIT ----------------
    st.subheader("💰 Profit Estimation")

    area = st.number_input("Enter Land Area (acres)", 1.0, 100.0, 1.0)

    if prediction in crop_data:
        data = crop_data[prediction]

        yield_total = data["yield"] * area
        revenue = yield_total * data["price"]
        profit = revenue - data["cost"]

        st.write(f"🌾 Total Yield: {yield_total} kg")
        st.write(f"💵 Revenue: ₹{revenue}")
        st.success(f"💰 Estimated Profit: ₹{profit}")
    else:
        st.warning("No profit data available for this crop")

    st.markdown("---")

    # ---------------- OTHER CROPS ----------------
    st.subheader("🌿 Other Suitable Crops")

    input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                              columns=['N','P','K','temperature','humidity','ph','rainfall'])

    probs = model.predict_proba(input_data)[0]
    crops = model.classes_

    prob_df = pd.DataFrame({
        "Crop": crops,
        "Suitability": probs
    }).sort_values(by="Suitability", ascending=False)

    top = prob_df.head(5)

    st.write(top)

    # Graph
    fig, ax = plt.subplots()
    ax.bar(top["Crop"], top["Suitability"])
    ax.set_title("Top Suitable Crops")
    ax.set_ylabel("Suitability Score")

    st.pyplot(fig)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("Developed using AI for Smart Agriculture 🌱")