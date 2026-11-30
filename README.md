# IEX RTM Electricity Price Forecasting Dashboard

A Streamlit dashboard for exploring the IEX Real-Time Market hourly dataset, comparing six machine-learning regression models, and viewing the saved 24-hour MCP forecast.

## Dashboard pages
- Overview
- Market trends
- Model comparison (validation and test)
- 24-hour forecast
- Explore your data (optional Excel upload)
- About the project

## Deploy publicly with Streamlit Community Cloud
1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Select Create app.
3. Repository: PrabalShahi/Renewable-Power-Trading-and-Solar-Generation-Forecasting
4. Branch: main
5. Main file path: app.py
6. Click Deploy.
7. Share the generated .streamlit.app URL.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data and privacy
The dashboard repository includes compact monthly/hourly summaries, model comparison CSVs and the saved forecast. The underlying consolidated Excel workbook is not committed to this public repository. Visitors can upload a workbook in the Explore Your Data page for local session analysis.

## Important
- Model results and the forecast are fixed project outputs supplied with the project.
- Uploading a workbook updates the data exploration page only; it does not retrain the models.
- The forecast is historical project output, not a live IEX feed.
- Use the validation set for model selection and reserve the test set for independent evaluation.

## Models
Linear Regression, Multiple Linear Regression, KNN Regression, Support Vector Regression, Decision Tree Regression and Random Forest Regression.
