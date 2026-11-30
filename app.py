from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="IEX RTM Forecasting",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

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

# Consistent dark styling across the entire Streamlit interface.
st.markdown(
    """
    <style>
    :root {
        color-scheme: dark;
        --bg: #080f1b;
        --surface: #101c2d;
        --surface-2: #142338;
        --border: #263951;
        --text: #e8f0fa;
        --muted: #9aacc2;
        --teal: #37d6bd;
        --blue: #6ba9ff;
    }

    html, body, [class*="css"] {
        color-scheme: dark !important;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {
        background: #080f1b !important;
        color: var(--text) !important;
    }

    [data-testid="stAppViewContainer"] {
        background:
          radial-gradient(ellipse at 85% 0%, rgba(24, 154, 143, .14), transparent 34%),
          radial-gradient(ellipse at 5% 20%, rgba(56, 112, 190, .10), transparent 30%),
          #080f1b !important;
    }

    [data-testid="stHeader"] {
        background: rgba(8, 15, 27, .92) !important;
        border-bottom: 1px solid rgba(130, 160, 190, .10);
    }

    [data-testid="stToolbar"] { right: 1rem; }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1a2b 0%, #0a1422 100%) !important;
        border-right: 1px solid #263951 !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        background: transparent !important;
    }
    [data-testid="stSidebar"] * {
        color: #e5eef8 !important;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        background: rgba(255,255,255,.035);
        border: 1px solid rgba(255,255,255,.04);
        padding: 9px 11px;
        border-radius: 9px;
        margin: 4px 0;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(55,214,189,.10);
        border-color: rgba(55,214,189,.25);
    }
    [data-testid="stSidebar"] hr {
        border-color: #2a3d54 !important;
    }

    h1, h2, h3, h4, h5, h6,
    p, label, span, div, li {
        color: inherit;
    }

    h1, h2, h3 {
        color: #edf5ff !important;
        letter-spacing: -.02em;
    }

    .hero {
        background: linear-gradient(112deg, #112943 0%, #153f5b 58%, #087b70 100%);
        border: 1px solid rgba(104, 190, 194, .22);
        padding: 27px 30px;
        border-radius: 17px;
        color: #f6fbff !important;
        margin: 4px 0 21px 0;
        box-shadow: 0 14px 35px rgba(0,0,0,.20);
    }
    .hero-kicker {
        color: #93d9d2 !important;
        font-size: 10px;
        text-transform: uppercase;
        letter-spacing: 1.8px;
        font-weight: 800;
    }
    .hero h1 {
        color: #ffffff !important;
        font-size: clamp(25px, 3vw, 34px);
        margin: 7px 0 6px 0;
        font-weight: 800;
    }
    .hero p {
        color: #d3e6ef !important;
        margin: 0;
        font-size: 14px;
    }

    .section-heading {
        color: #e9f2fd !important;
        font-size: 19px;
        font-weight: 800;
        margin: 12px 0 12px 0;
    }

    .metric-card {
        background: linear-gradient(145deg, #14243a, #101c2d);
        border: 1px solid #2a405b;
        border-radius: 14px;
        padding: 17px 18px;
        min-height: 108px;
        box-shadow: 0 7px 22px rgba(0,0,0,.16);
    }
    .metric-label {
        color: #94a9c1 !important;
        text-transform: uppercase;
        font-size: 10px;
        letter-spacing: .85px;
        font-weight: 800;
    }
    .metric-value {
        color: #f2f7ff !important;
        font-size: 25px;
        font-weight: 800;
        margin-top: 8px;
        letter-spacing: -.5px;
    }
    .metric-help {
        color: #8196ae !important;
        font-size: 11px;
        margin-top: 3px;
    }

    .panel {
        background: #101c2d;
        border: 1px solid #263951;
        border-radius: 15px;
        padding: 16px 18px;
        box-shadow: 0 7px 22px rgba(0,0,0,.13);
        margin-bottom: 14px;
    }
    .panel-title {
        color: #e8f1fb !important;
        font-size: 14px;
        font-weight: 800;
        margin-bottom: 3px;
    }
    .note {
        background: rgba(26, 137, 123, .13);
        border: 1px solid rgba(55, 214, 189, .24);
        border-left: 4px solid #37d6bd;
        padding: 13px 15px;
        border-radius: 9px;
        color: #c9e9e5 !important;
        font-size: 13px;
        line-height: 1.55;
    }
    .warning-note {
        background: rgba(196, 135, 38, .12);
        border: 1px solid rgba(220, 164, 76, .25);
        border-left: 4px solid #e0a94f;
        padding: 13px 15px;
        border-radius: 9px;
        color: #f0d9ad !important;
        font-size: 13px;
        line-height: 1.55;
    }

    div[data-testid="stMetric"] {
        background: #101c2d !important;
        border: 1px solid #2a405b !important;
        border-radius: 13px !important;
        padding: 13px 15px !important;
        box-shadow: 0 6px 18px rgba(0,0,0,.13);
    }
    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
        color: #9aacc2 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #f1f6ff !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
        color: #37d6bd !important;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background: #101c2d !important;
        border: 1px solid #263951 !important;
        border-radius: 11px !important;
        overflow: hidden;
    }
    [data-testid="stDataFrame"] * {
        color: #dbe7f5 !important;
    }

    [data-baseweb="select"] > div,
    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div {
        background: #142338 !important;
        border-color: #344b66 !important;
        color: #eaf2fb !important;
    }
    [data-baseweb="select"] *,
    [data-baseweb="input"] input {
        color: #eaf2fb !important;
    }
    [data-baseweb="popover"],
    [data-baseweb="menu"] {
        background: #142338 !important;
        color: #eaf2fb !important;
    }
    [role="option"] {
        background: #142338 !important;
        color: #eaf2fb !important;
    }
    [role="option"]:hover {
        background: #1d3851 !important;
    }

    .stButton button, .stDownloadButton button {
        background: #173d56 !important;
        color: #effaff !important;
        border: 1px solid #2e6577 !important;
        border-radius: 9px !important;
    }
    .stButton button:hover, .stDownloadButton button:hover {
        background: #176c68 !important;
        border-color: #37d6bd !important;
        color: #ffffff !important;
    }

    [data-testid="stAlert"] {
        background: #142338 !important;
        border: 1px solid #344b66 !important;
        color: #e7eff8 !important;
    }
    [data-testid="stCaptionContainer"] {
        color: #90a4ba !important;
    }
    [data-testid="stPlotlyChart"] {
        background: #101c2d !important;
        border: 1px solid #263951 !important;
        border-radius: 14px;
        padding: 7px 8px 2px 8px;
    }
    .footer {
        color: #71869d !important;
        font-size: 11px;
        border-top: 1px solid #263951;
        padding: 17px 0 4px 0;
        margin-top: 24px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def money(value, decimals=2):
    return f"₹{float(value):,.{decimals}f}"


def hero(title, subtitle, section):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-kicker">IEX REAL-TIME MARKET · ML PROJECT · {section}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label, value, help_text=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-help">{help_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_chart(fig, height=360):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        margin=dict(l=18, r=18, t=56, b=18),
        paper_bgcolor="#101c2d",
        plot_bgcolor="#101c2d",
        font=dict(family="Arial, sans-serif", color="#c9d7e8", size=12),
        title=dict(font=dict(size=16, color="#edf5ff")),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color="#c9d7e8"),
        ),
        hoverlabel=dict(
            bgcolor="#1b3048",
            bordercolor="#3c617d",
            font=dict(color="#f4f8ff"),
        ),
    )
    fig.update_xaxes(
        showgrid=False,
        linecolor="#344b66",
        tickfont=dict(color="#9fb1c7"),
        title_font=dict(color="#b8c8db"),
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor="#26384e",
        zerolinecolor="#26384e",
        tickfont=dict(color="#9fb1c7"),
        title_font=dict(color="#b8c8db"),
    )
    return fig


# ----------------------- Sidebar ----------------------------

with st.sidebar:
    st.markdown("## ⚡ IEX RTM")
    st.caption("Electricity Price Forecasting")
    st.divider()
    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Market Trends",
            "Model Comparison",
            "24-Hour Forecast",
            "About Project",
        ],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("**PROJECT SNAPSHOT**")
    st.caption("7,308 hourly observations")
    st.caption("6 regression algorithms")
    st.caption("24-hour price forecast")
    st.divider()
    st.caption("Historical academic project outputs")


# ----------------------- Overview ----------------------------

if page == "Overview":
    hero(
        "Electricity Market Intelligence",
        "Historical MCP patterns, six-model comparison and hourly forecasting results.",
        "OVERVIEW",
    )

    cards = st.columns(4)
    items = [
        ("Hourly observations", "7,308", "December 2025 – October 2026"),
        ("Average MCP", "₹3,397.85", "Per MWh"),
        ("Highest observed MCP", "₹9,999.99", "Per MWh"),
        ("Models evaluated", "6", "Regression algorithms"),
    ]
    for col, (label, value, sub) in zip(cards, items):
        with col:
            metric_card(label, value, sub)

    st.write("")
    left, right = st.columns([1.25, 1])
    with left:
        fig = px.line(
            monthly,
            x="Month",
            y="average_mcp",
            markers=True,
            title="Average MCP by month",
            labels={"Month": "Month", "average_mcp": "Average MCP (₹/MWh)"},
        )
        fig.update_traces(line=dict(color="#37d6bd", width=3), marker=dict(size=7))
        st.plotly_chart(style_chart(fig, 390), use_container_width=True)

    with right:
        fig = px.bar(
            hourly,
            x="Hour",
            y="average_mcp",
            title="Average MCP by hour",
            labels={"average_mcp": "Average MCP (₹/MWh)"},
        )
        fig.update_traces(marker_color="#6ba9ff")
        fig.update_xaxes(tickmode="linear", dtick=2, range=[-0.5, 23.5])
        st.plotly_chart(style_chart(fig, 390), use_container_width=True)

    st.markdown('<div class="section-heading">Model performance at a glance</div>', unsafe_allow_html=True)
    best_validation = validation.loc[validation["MAE"].idxmin()]
    best_test = test.loc[test["MAE"].idxmin()]
    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Best validation model", str(best_validation["Model"]), "Selected using validation MAE")
    with c2:
        metric_card("Validation MAE", money(best_validation["MAE"]) + "/MWh", "Lower is better")
    with c3:
        metric_card("Lowest test MAE", str(best_test["Model"]), money(best_test["MAE"]) + "/MWh")

    st.markdown(
        '<div class="note"><b>Model selection:</b> Random Forest was selected using validation performance. '
        'The held-out test comparison is shown separately as an independent check.</div>',
        unsafe_allow_html=True,
    )


# ----------------------- Market Trends -----------------------

elif page == "Market Trends":
    hero(
        "Market Trends & Behaviour",
        "Explore historical price patterns by hour and month.",
        "MARKET TRENDS",
    )

    c1, c2 = st.columns(2)
    with c1:
        fig = px.line(
            hourly,
            x="Hour",
            y="average_mcp",
            markers=True,
            title="Average MCP by hour",
            labels={"average_mcp": "Average MCP (₹/MWh)"},
        )
        fig.update_traces(line=dict(color="#37d6bd", width=2.8))
        fig.update_xaxes(tickmode="linear", dtick=2, range=[-0.5, 23.5])
        st.plotly_chart(style_chart(fig, 370), use_container_width=True)

    with c2:
        fig = px.bar(
            monthly,
            x="Month",
            y="average_mcp",
            title="Average MCP by month",
            labels={"average_mcp": "Average MCP (₹/MWh)"},
        )
        fig.update_traces(marker_color="#28b9a8")
        st.plotly_chart(style_chart(fig, 370), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        fig = px.line(
            monthly,
            x="Month",
            y="observations",
            markers=True,
            title="Observations per month",
            labels={"observations": "Hourly records"},
        )
        fig.update_traces(line=dict(color="#6ba9ff", width=2.5))
        st.plotly_chart(style_chart(fig, 350), use_container_width=True)

    with c4:
        fig = px.line(
            hourly,
            x="Hour",
            y="std_mcp",
            markers=True,
            title="Price variation by hour",
            labels={"std_mcp": "MCP standard deviation"},
        )
        fig.update_traces(line=dict(color="#e6ad59", width=2.5))
        fig.update_xaxes(tickmode="linear", dtick=2, range=[-0.5, 23.5])
        st.plotly_chart(style_chart(fig, 350), use_container_width=True)

    st.markdown('<div class="section-heading">Hourly market summary</div>', unsafe_allow_html=True)
    st.dataframe(hourly.round(2), use_container_width=True, hide_index=True)

    st.markdown('<div class="section-heading">Monthly market summary</div>', unsafe_allow_html=True)
    st.dataframe(monthly.round(2), use_container_width=True, hide_index=True)


# ----------------------- Model Comparison -------------------

elif page == "Model Comparison":
    hero(
        "Machine Learning Model Comparison",
        "Compare the six algorithms using validation and held-out test metrics.",
        "MODEL COMPARISON",
    )

    metric = st.selectbox(
        "Evaluation metric",
        ["MAE", "RMSE", "R2", "WAPE_percent"],
        format_func=lambda value: {
            "MAE": "MAE (lower is better)",
            "RMSE": "RMSE (lower is better)",
            "R2": "R² (higher is better)",
            "WAPE_percent": "WAPE % (lower is better)",
        }[value],
    )
    higher_is_better = metric == "R2"
    validation_sorted = validation.sort_values(metric, ascending=not higher_is_better)
    test_sorted = test.sort_values(metric, ascending=not higher_is_better)
    validation_best = validation_sorted.iloc[0]
    test_best = test_sorted.iloc[0]

    a, b, c = st.columns(3)
    with a:
        metric_card("Validation leader", validation_best["Model"], "Based on selected metric")
    with b:
        metric_card("Validation score", f"{validation_best[metric]:.3f}", metric)
    with c:
        metric_card("Test leader", test_best["Model"], "Independent test comparison")

    st.markdown('<div class="section-heading">Validation results</div>', unsafe_allow_html=True)
    fig = px.bar(
        validation_sorted,
        x="Model",
        y=metric,
        color=metric,
        text_auto=".3f",
        title="Validation set",
        color_continuous_scale=["#174b68", "#2ba99c", "#91e3d4"],
    )
    fig.update_layout(xaxis_tickangle=-18, coloraxis_colorbar_title=metric)
    st.plotly_chart(style_chart(fig, 410), use_container_width=True)
    st.dataframe(validation_sorted.round(4), use_container_width=True, hide_index=True)
    st.download_button(
        "Download validation comparison",
        validation.to_csv(index=False).encode("utf-8"),
        "validation_comparison.csv",
        "text/csv",
    )

    st.markdown('<div class="section-heading">Held-out test results</div>', unsafe_allow_html=True)
    fig = px.bar(
        test_sorted,
        x="Model",
        y=metric,
        color=metric,
        text_auto=".3f",
        title="Test set",
        color_continuous_scale=["#174b68", "#397fc0", "#a5d1ff"],
    )
    fig.update_layout(xaxis_tickangle=-18, coloraxis_colorbar_title=metric)
    st.plotly_chart(style_chart(fig, 410), use_container_width=True)
    st.dataframe(test_sorted.round(4), use_container_width=True, hide_index=True)
    st.download_button(
        "Download test comparison",
        test.to_csv(index=False).encode("utf-8"),
        "test_comparison.csv",
        "text/csv",
    )

    comparison = validation[["Model", metric]].merge(
        test[["Model", metric]],
        on="Model",
        suffixes=("_validation", "_test"),
    )
    fig = go.Figure()
    fig.add_bar(
        name="Validation",
        x=comparison["Model"],
        y=comparison[f"{metric}_validation"],
        marker_color="#37d6bd",
    )
    fig.add_bar(
        name="Test",
        x=comparison["Model"],
        y=comparison[f"{metric}_test"],
        marker_color="#6ba9ff",
    )
    fig.update_layout(barmode="group", title="Validation vs test comparison")
    st.plotly_chart(style_chart(fig, 410), use_container_width=True)

    st.markdown(
        '<div class="note">Choose the final model using validation data. Keep the test set for independent evaluation.</div>',
        unsafe_allow_html=True,
    )


# ----------------------- 24-Hour Forecast -------------------

elif page == "24-Hour Forecast":
    hero(
        "24-Hour MCP Forecast",
        "Explore the saved hourly forecast generated by the Random Forest model.",
        "PRICE FORECAST",
    )
    predicted = forecast["Predicted_MCP_Rs_per_MWh"]

    a, b, c, d = st.columns(4)
    with a:
        metric_card("Forecast horizon", f"{len(forecast)} hours", "Hourly predictions")
    with b:
        metric_card("Average prediction", money(predicted.mean()), "₹/MWh")
    with c:
        metric_card("Minimum prediction", money(predicted.min()), "₹/MWh")
    with d:
        metric_card("Maximum prediction", money(predicted.max()), "₹/MWh")

    fig = px.line(
        forecast,
        x="Forecast_Timestamp",
        y="Predicted_MCP_Rs_per_MWh",
        markers=True,
        labels={
            "Forecast_Timestamp": "Forecast time",
            "Predicted_MCP_Rs_per_MWh": "Predicted MCP (₹/MWh)",
        },
    )
    fig.update_traces(
        line=dict(color="#37d6bd", width=3),
        marker=dict(size=8, color="#9af0df"),
        fill="tozeroy",
        fillcolor="rgba(55,214,189,.08)",
    )
    fig.update_layout(title="Predicted MCP across the next 24 forecast hours")
    st.plotly_chart(style_chart(fig, 460), use_container_width=True)

    st.markdown('<div class="section-heading">Hourly forecast values</div>', unsafe_allow_html=True)
    display_forecast = forecast.copy()
    display_forecast["Predicted_MCP_Rs_per_MWh"] = display_forecast[
        "Predicted_MCP_Rs_per_MWh"
    ].round(2)
    st.dataframe(display_forecast, use_container_width=True, hide_index=True)
    st.download_button(
        "Download forecast CSV",
        forecast.to_csv(index=False).encode("utf-8"),
        "24_hour_mcp_forecast.csv",
        "text/csv",
    )
    st.markdown(
        '<div class="warning-note">This is the saved historical forecast for 27–28 October 2026, not a live IEX feed. '
        'A current forecast requires updated market data and model retraining.</div>',
        unsafe_allow_html=True,
    )


# ----------------------- About Project ----------------------

elif page == "About Project":
    hero(
        "About This Project",
        "A course-level supervised machine learning project for electricity market price estimation.",
        "PROJECT METHODOLOGY",
    )
    st.markdown('<div class="section-heading">Project objective</div>', unsafe_allow_html=True)
    st.write(
        "Estimate hourly IEX Real-Time Market Clearing Price (MCP) using historical market data "
        "and compare six regression algorithms."
    )

    st.markdown('<div class="section-heading">Algorithms included</div>', unsafe_allow_html=True)
    algorithms = pd.DataFrame(
        {
            "Algorithm": [
                "Linear Regression",
                "Multiple Linear Regression",
                "KNN Regression",
                "Support Vector Regression",
                "Decision Tree Regression",
                "Random Forest Regression",
            ],
            "Approach": [
                "One predictor",
                "Multiple predictors",
                "Similar observations",
                "Support-vector regression",
                "Tree-based rules",
                "Ensemble of decision trees",
            ],
        }
    )
    st.dataframe(algorithms, use_container_width=True, hide_index=True)

    st.markdown('<div class="section-heading">Evaluation metrics</div>', unsafe_allow_html=True)
    st.markdown(
        """
        - **MAE:** average absolute difference between actual and predicted MCP.
        - **RMSE:** gives greater weight to larger prediction errors.
        - **R²:** summarizes the proportion of target variation explained by the model.
        - **WAPE:** expresses total absolute error relative to total actual MCP.
        """
    )

    st.markdown(
        '<div class="warning-note">The saved model comparison and 24-hour predictions are fixed project outputs. '
        'The dashboard presents historical academic results, not a live exchange feed.</div>',
        unsafe_allow_html=True,
    )
    st.info(
        "Suggested presentation explanation: “We compared six regression algorithms using "
        "chronological validation and test data. Random Forest was selected based on validation "
        "performance. We then generated a 24-hour hourly MCP forecast and reviewed the results "
        "using visualizations and evaluation metrics.”"
    )


st.markdown(
    '<div class="footer">IEX RTM Electricity Price Forecasting · Public academic dashboard · Historical project outputs</div>',
    unsafe_allow_html=True,
)
