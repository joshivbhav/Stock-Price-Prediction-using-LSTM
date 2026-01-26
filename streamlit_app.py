import streamlit as st
import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
import pickle

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Stock Price Prediction", layout="centered")

st.title("📈 Stock Price Prediction App")
st.write("Predict next-day stock price using LSTM model")

# -------------------------------
# LOAD MODEL & SCALER
# -------------------------------
model = load_model("lstm_model.h5")

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# -------------------------------
# USER INPUT
# -------------------------------
ticker = st.text_input("Enter Stock Symbol", "AAPL")
start_date = st.date_input("Start Date", pd.to_datetime("2015-01-01"))
end_date = st.date_input("End Date", pd.to_datetime("2024-01-01"))

if st.button("Predict Stock Price"):
    # -------------------------------
    # FETCH DATA
    # -------------------------------
    data = yf.download(ticker, start=start_date, end=end_date)

    if data.empty:
        st.error("No data found. Please check stock symbol.")
    else:
        st.success("Data loaded successfully!")

        st.subheader("Stock Data")
        st.dataframe(data.tail())

        # -------------------------------
        # PREPROCESS DATA
        # -------------------------------
        close_prices = data["Close"].values.reshape(-1, 1)
        scaled_data = scaler.transform(close_prices)

        last_60_days = scaled_data[-60:]
        last_60_days = np.reshape(last_60_days, (1, 60, 1))

        # -------------------------------
        # PREDICTION
        # -------------------------------
        predicted_price = model.predict(last_60_days)
        predicted_price = scaler.inverse_transform(predicted_price)

        st.subheader("📌 Predicted Next Day Price")
        st.write(f"**₹ {predicted_price[0][0]:.2f}**")

        # -------------------------------
        # PLOT
        # -------------------------------
        st.subheader("📊 Closing Price Trend")

        plt.figure()
        plt.plot(data["Close"])
        plt.xlabel("Time")
        plt.ylabel("Stock Price")
        plt.title("Stock Closing Price")
        st.pyplot(plt)

import pickle

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)
