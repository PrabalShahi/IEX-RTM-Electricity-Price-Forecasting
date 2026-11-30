from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="IEX RTM Forecasting", page_icon="⚡", layout="wide")

ROOT = Path(__file__).parent
DATA = ROOT / "data"

@st.cache_data
def read_csv(name):
    return pd.read_csv(DATA / name)

validation = read_csv("Validation_Model_Comparison.csv")
test = read_csv("Test_Model_Comparison.csv")
forecast = read_csv("24_Hour_MCP_Forecast.csv")
hourly = read_csv("Hourly_Summary.csv")
monthly = read_csv("Monthly_Summary.csv")

forecast["Forecast_Timestamp"] = pd.to_datetime(forecast["Forecast_Timestamp"])

st.markdown("""
<style>
.stApp {background:#f4f7fb;color:#17324d}
[data-testid="stSidebar"] {background:#102a43}
[data-testid="stSidebar"] * {color:#f2f7fb}
.hero {background:linear-gradient(115deg,#102a43,#174b68 65%,#0e766d);padding:25px 28px;border-radius:16px;color:white;margin-bottom:18px}
.hero h1 {color:white;font-size:29px;margin:5px 0}
.hero p {color:#d8e9ee;margin:0}
.metric {background:white;border:1px solid #e2eaf1;border-radius:13px;padding:16px 18px;min-height:102px}
.metric small {color:#718096;text-transform:uppercase;letter-spacing:.7px;font-size:11px;font-weight:700}
.metric h2 {color:#173954;margin:7px 0 0;font-size:23px}
.block {background:white;border:1px solid #e2eaf1;border-radius:14px;padding:16px;margin-bottom:15px}
.note {background:#e8f5f2;border-left:4px solid #159586;padding:12px 14px;border-radius:8px;color:#285b58}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚡ IEX RTM")
    st.caption("Electricity Price Forecasting")
    page = st.radio("NAVIGATION", [
        "Overview", "Market Trends", "Model Comparison",
        "24-Hour Forecast", "Explore Your Data", "About Project"
    ])
    st.divider()
    uploaded = st.file_uploader("Optional: upload consolidated Excel data", type=["xlsx"])
    st.caption("Historical summary charts and model results are preloaded.")

def hero(title, subtitle):
    st.markdown(f'<div class="hero"><div style="font-size:11px;letter-spacing:1.5px;color:#b9d7df">IEX REAL-TIME MARKET · ML PROJECT</div><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

def money(x):
    return f"₹{float(x):,.2f}"

if page == "Overview":
    hero("Electricity Market Intelligence", "Historical MCP patterns, six-model comparison and hourly forecasting results.")
    cards = st.columns(4)
    items = [
        ("Hourly observations", "7,308", "Dec 2025 – Oct 2026"),
        ("Average MCP", "₹3,397.85", "Per MWh"),
        ("Highest observed MCP", "₹9,999.99", "Per MWh"),
        ("Models evaluated", "6", "Regression algorithms"),
    ]
    for col, (label, value, sub) in zip(cards, items):
        with col:
            st.markdown(f'<div class="metric"><small>{label}</small><h2>{value}</h2><span style="color:#8291a2;font-size:11px">{sub}</span></div>', unsafe_allow_html=True)
    st.write("")
    left, right = st.columns([1.25,1])
    with left:
        st.markdown('<div class="block"><b>Average MCP by month</b></div>', unsafe_allow_html=True)
        fig = px.line(monthly, x="Month", y="average_mcp", markers=True,
                      labels={"Month":"Month","average_mcp":"Average MCP (₹/MWh)"})
        fig.update_traces(line_color="#159586", line_width=3)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown('<div class="block"><b>Average MCP by hour</b></div>', unsafe_allow_html=True)
        fig = px.bar(hourly, x="Hour", y="average_mcp",
                     labels={"average_mcp":"Average MCP (₹/MWh)"})
        fig.update_traces(marker_color="#367db1")
        st.plotly_chart(fig, use_container_width=True)
    best = validation.loc[validation["MAE"].idxmin()]
    c1, c2, c3 = st.columns(3)
    c1.metric("Best validation model", best["Model"])
    c2.metric("Validation MAE", money(best["MAE"]) + "/MWh")
    best_test = test.loc[test["MAE"].idxmin()]
    c3.metric("Lowest test MAE", best_test["Model"])
    st.markdown('<div class="note">Random Forest was selected using validation performance. The held-out test comparison is shown separately as an independent check.</div>', unsafe_allow_html=True)

elif page == "Market Trends":
    hero("Market Trends & Behaviour", "Explore historical price patterns by hour and month.")
    c1,c2 = st.columns(2)
    with c1:
        fig = px.line(hourly, x="Hour", y="average_mcp", markers=True,
                      labels={"average_mcp":"Average MCP (₹/MWh)"}, title="Average MCP by hour")
        fig.update_xaxes(dtick=1)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.bar(monthly, x="Month", y="average_mcp",
                     labels={"average_mcp":"Average MCP (₹/MWh)"}, title="Average MCP by month")
        fig.update_traces(marker_color="#159586")
        st.plotly_chart(fig, use_container_width=True)
    c3,c4 = st.columns(2)
    with c3:
        fig = px.line(monthly, x="Month", y="observations", markers=True,
                      title="Observations per month", labels={"observations":"Hourly records"})
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        fig = px.line(hourly, x="Hour", y="std_mcp", markers=True,
                      title="Price variation by hour", labels={"std_mcp":"MCP standard deviation"})
        fig.update_xaxes(dtick=1)
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Hourly market summary")
    st.dataframe(hourly.round(2), use_container_width=True, hide_index=True)
    st.subheader("Monthly market summary")
    st.dataframe(monthly.round(2), use_container_width=True, hide_index=True)

elif page == "Model Comparison":
    hero("Machine Learning Model Comparison", "Compare the six algorithms using validation and held-out test metrics.")
    metric = st.selectbox("Evaluation metric", ["MAE","RMSE","R2","WAPE_percent"],
                          format_func=lambda x: {"MAE":"MAE (lower is better)","RMSE":"RMSE (lower is better)","R2":"R² (higher is better)","WAPE_percent":"WAPE % (lower is better)"}[x])
    higher = metric == "R2"
    v = validation.sort_values(metric, ascending=not higher)
    t = test.sort_values(metric, ascending=not higher)
    vbest = v.iloc[0]; tbest = t.iloc[0]
    a,b,c = st.columns(3)
    a.metric("Validation leader", vbest["Model"])
    b.metric("Validation score", f"{vbest[metric]:.3f}")
    c.metric("Test leader", tbest["Model"])
    st.subheader("Validation results")
    fig = px.bar(v, x="Model", y=metric, color=metric, text_auto=".3f",
                 title="Validation set", color_continuous_scale="Teal")
    fig.update_layout(xaxis_tickangle=-20)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(v.round(4), use_container_width=True, hide_index=True)
    st.download_button("Download validation comparison", validation.to_csv(index=False), "validation_comparison.csv", "text/csv")
    st.subheader("Test results")
    fig = px.bar(t, x="Model", y=metric, color=metric, text_auto=".3f",
                 title="Held-out test set", color_continuous_scale="Blues")
    fig.update_layout(xaxis_tickangle=-20)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(t.round(4), use_container_width=True, hide_index=True)
    st.download_button("Download test comparison", test.to_csv(index=False), "test_comparison.csv", "text/csv")
    joined = validation[["Model",metric]].merge(test[["Model",metric]], on="Model", suffixes=("_validation","_test"))
    fig = go.Figure()
    fig.add_bar(name="Validation", x=joined["Model"], y=joined[f"{metric}_validation"])
    fig.add_bar(name="Test", x=joined["Model"], y=joined[f"{metric}_test"])
    fig.update_layout(barmode="group", title="Validation vs test")
    st.plotly_chart(fig, use_container_width=True)
    st.info("Choose the final model using validation data. Keep the test set for independent evaluation.")

elif page == "24-Hour Forecast":
    hero("24-Hour MCP Forecast", "Explore the saved hourly forecast generated by the Random Forest model.")
    p = forecast["Predicted_MCP_Rs_per_MWh"]
    a,b,c,d = st.columns(4)
    a.metric("Forecast horizon", f"{len(forecast)} hours")
    b.metric("Average prediction", money(p.mean()))
    c.metric("Minimum prediction", money(p.min()))
    d.metric("Maximum prediction", money(p.max()))
    fig = px.line(forecast, x="Forecast_Timestamp", y="Predicted_MCP_Rs_per_MWh",
                  markers=True, labels={"Forecast_Timestamp":"Forecast time","Predicted_MCP_Rs_per_MWh":"Predicted MCP (₹/MWh)"})
    fig.update_traces(line_color="#159586", line_width=3, marker_size=7)
    st.plotly_chart(fig, use_container_width=True)
    show = forecast.copy()
    show["Predicted_MCP_Rs_per_MWh"] = show["Predicted_MCP_Rs_per_MWh"].round(2)
    st.dataframe(show, use_container_width=True, hide_index=True)
    st.download_button("Download forecast CSV", forecast.to_csv(index=False), "24_hour_mcp_forecast.csv", "text/csv")
    st.warning("This is the saved historical forecast for 27–28 October 2026, not a live IEX feed. A current forecast requires updated market data and model retraining.")

elif page == "Explore Your Data":
    hero("Explore Your Data", "Upload a consolidated workbook to inspect its hourly observations.")
    if uploaded is None:
        st.info("Upload your consolidated Excel workbook using the sidebar. The public dashboard's trend charts and model results are already available without uploading.")
    else:
        try:
            xls = pd.ExcelFile(uploaded)
            sheet = "Consolidated Data" if "Consolidated Data" in xls.sheet_names else xls.sheet_names[0]
            raw = pd.read_excel(uploaded, sheet_name=sheet)
            raw["Date"] = pd.to_datetime(raw["Date"], errors="coerce")
            raw["Timestamp"] = raw["Date"] + pd.to_timedelta(pd.to_numeric(raw["Hour"], errors="coerce"), unit="h")
            raw = raw.sort_values("Timestamp")
            st.metric("Rows loaded", f"{len(raw):,}")
            st.dataframe(raw.head(500), use_container_width=True, hide_index=True)
            if "MCP (Rs/MWh) *" in raw:
                fig = px.line(raw, x="Timestamp", y="MCP (Rs/MWh) *", title="Uploaded MCP time series")
                st.plotly_chart(fig, use_container_width=True)
                fig = px.histogram(raw, x="MCP (Rs/MWh) *", nbins=50, title="Uploaded MCP distribution")
                st.plotly_chart(fig, use_container_width=True)
            st.download_button("Download loaded data as CSV", raw.to_csv(index=False), "uploaded_rtm_data.csv", "text/csv")
        except Exception as e:
            st.error(f"Could not read workbook: {e}")

else:
    hero("About This Project", "A course-level supervised machine learning project for electricity market price estimation.")
    st.subheader("Project objective")
    st.write("Estimate hourly IEX Real-Time Market Clearing Price (MCP) using historical market data and compare six regression algorithms.")
    st.subheader("Algorithms")
    st.table(pd.DataFrame({
        "Algorithm":["Linear Regression","Multiple Linear Regression","KNN Regression","Support Vector Regression","Decision Tree Regression","Random Forest Regression"],
        "Approach":["One predictor","Multiple predictors","Similar observations","Support-vector regression","Tree-based rules","Ensemble of decision trees"]
    }))
    st.subheader("Evaluation metrics")
    st.write("MAE and RMSE measure prediction error; R² summarizes explained variation; WAPE expresses total absolute error relative to total actual prices.")
    st.warning("The saved model comparison and 24-hour predictions are fixed project outputs. Uploading a workbook updates its data preview only; it does not retrain the models.")

st.caption("IEX RTM Electricity Price Forecasting · Public academic dashboard · Historical project outputs")
