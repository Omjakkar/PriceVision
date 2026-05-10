import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load(r"C:\Users\hp\projects\laptop_price_model.pkl")

st.title("💻 Laptop Price Predictor")

# User Inputs
cpu = st.selectbox("CPU", ["Intel Core i5", "Intel Core i7", "AMD Ryzen 5"])
ram = st.selectbox("RAM (GB)", [4, 8, 16, 32])
graphics = st.selectbox("Graphics", ["Intel UHD Graphics", "NVIDIA GTX 1650"])
harddisk = st.selectbox("Harddisk", ["256 GB", "512 GB", "1 TB","2TB"])
screen_size = st.slider("Screen Size", 13.0, 17.0, 15.6)
cpu_speed = st.slider("CPU Speed (GHz)", 1.0, 5.0, 2.5)
rating = st.slider("Rating", 1.0, 5.0, 4.0)
brand = st.selectbox("Brand", ["Dell", "HP", "Lenovo", "Acer","MSI","ROKC"])
OS = st.selectbox("Operating System", ["Windows 11", "Windows 10","windows 11 pro"])

# Prediction button
if st.button("Predict Price"):
    new_data = pd.DataFrame([{
        'cpu': cpu,
        'ram': float(ram),
        'graphics': graphics,
        'harddisk': harddisk,
        'screen_size': float(screen_size),
        'cpu_speed': float(cpu_speed),
        'rating': float(rating),
        'brand': brand,
        'OS': OS
    }])

    prediction = model.predict(new_data)

    st.success(f"💰 Predicted Price: ₹{prediction[0]:,.2f}")