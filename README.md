# IEX RTM Electricity Price Forecasting

A Streamlit dashboard for an academic project on hourly Indian Electricity Exchange (IEX) Real-Time Market (RTM) Market Clearing Price (MCP) analysis and forecasting.

## Dashboard
- Overview
- Market analytics
- Hourly and monthly trends
- Comparison of six regression models
- Saved 24-hour forecast
- Data explorer
- Project methodology

## Deploy
This app is designed for Streamlit Community Cloud. In Streamlit, choose this repository, branch `main`, and main file path `app.py`.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

The supplied model-comparison and forecast CSV files are project outputs, not a live IEX feed. Update the workbook and retrain models before using the app for current forecasting.

## Models
Linear Regression, Multiple Linear Regression, KNN Regression, Support Vector Regression, Decision Tree Regression, Random Forest Regression.
