<img width="1918" height="1079" alt="Screenshot 2026-01-26 131944" src="https://github.com/user-attachments/assets/5b5379de-cb00-4543-b095-1b0a26265c0f" />📈 Stock Price Prediction using LSTM
📌 Overview
This project is a Stock Price Prediction Web Application built using Deep Learning (LSTM) and Streamlit. The application predicts the next-day closing price of a selected stock based on historical market data fetched from Yahoo Finance.
The goal of this project is to demonstrate how Long Short-Term Memory (LSTM) networks can be applied to time-series data for financial forecasting, along with deploying the model using an interactive web interface.
________________________________________
🚀 Features
•	Predicts next-day stock closing price
•	Uses real-time historical stock data from Yahoo Finance
•	Interactive Streamlit-based UI
•	Data preprocessing with Min-Max Scaling
•	Visualization of historical closing prices
________________________________________
🛠️ Tech Stack
•	Python
•	TensorFlow / Keras (LSTM model)
•	Streamlit (Web Interface)
•	NumPy & Pandas (Data Processing)
•	Matplotlib (Visualization)
•	yFinance (Stock Market Data)
•	Pickle (Model & Scaler Persistence)
________________________________________
📂 Project Structure
Stock-Price-Prediction/
│
├── streamlit_app.py        # Streamlit application file
├── lstm_model.h5           # Trained LSTM model
├── scaler.pkl              # Min-Max scaler
├── requirements.txt        # Required dependencies
└── README.md               # Project documentation
________________________________________
⚙️ How the Project Works
1.	User enters the stock ticker symbol (e.g., AAPL)
2.	Historical stock data is fetched using Yahoo Finance API
3.	Closing prices are scaled using Min-Max Scaler
4.	Last 60 days of data are fed into the LSTM model
5.	Model predicts the next-day closing price
6.	Result is displayed along with a price trend graph
________________________________________
🖥️ Streamlit Application Flow
Inputs:
•	Stock Symbol
•	Start Date
•	End Date
Outputs:
•	Predicted next-day stock price
•	Historical closing price graph
•	Recent stock data table
________________________________________
📸 Screenshots
   
______________<img width="1918" height="1079" alt="Screenshot 2026-01-26 131944" src="https://github.com/user-attachments/assets/ac3ade56-15bd-4f8e-b04a-5e554aaabf38" />
_____________________<img width="1919" height="1079" alt="Screenshot 2026-01-26 132017" src="https://github.com/user-attachments/assets/8f7355c5-eeff-4a6a-90ec-bfeef1ee1367" />
_____<img width="1919" height="1079" alt="Screenshot 2026-01-26 132033" src="https://github.com/user-attachments/assets/98a85cab-8e22-4ea9-9e70-eb4a65586613" />

🎥 Demo Video
 
_____________![download](https://github.com/user-attachments/assets/f4a024ca-4570-44cf-938a-7ffcb61e4213)
___________________________
▶️ How to Run the Project
Step 1: Install Dependencies
pip install -r requirements.txt
Step 2: Run Streamlit App
streamlit run streamlit_app.py
________________________________________
📊 Model Details
•	Model Type: LSTM (Long Short-Term Memory)
•	Input Window: Last 60 days
•	Output: Next-day closing price
•	Loss Function: Mean Squared Error (MSE)
•	Optimizer: Adam
________________________________________
🔮 Future Enhancements
•	Multi-day price prediction
•	Support for multiple technical indicators
•	Model retraining from UI
•	Deployment on cloud platforms
________________________________________
👨‍💻 Author
Vaibhav Joshi

