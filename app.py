import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="Montgomery Farm Dashboard",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar
st.sidebar.title("🌾 Montgomery Farm")
st.sidebar.caption("Private daily check-in")
page = st.sidebar.radio(
    "Navigate",
    ["Overview", "Markets", "Weather", "Inventory & Contracts", "Prepay"]
)

# Mock data helpers
def mock_markets():
    crops = ["Corn", "Soybeans", "Wheat", "Canola"]
    data = []
    for crop in crops:
        price = round(random.uniform(4.2, 12.5), 2)
        change = round(random.uniform(-0.15, 0.18), 2)
        data.append({
            "Crop": crop,
            "Front Month": f"${price:.2f}",
            "Change": f"{change:+.2f}",
            "Next Month": f"${price + random.uniform(-0.3, 0.4):.2f}"
        })
    return pd.DataFrame(data)

def mock_weather():
    locations = [
        ("Park River, ND", 28, 18, 20),
        ("Midwest US", 32, 22, 15),
        ("Mato Grosso, Brazil", 31, 24, 40),
        ("Black Sea", 18, 8, 10),
    ]
    rows = []
    for name, high, low, precip in locations:
        rows.append({
            "Location": name,
            "High °F": high,
            "Low °F": low,
            "Precip %": precip
        })
    return pd.DataFrame(rows)

# Overview
if page == "Overview":
    st.title("Farm Dashboard")
    st.caption(f"Updated {datetime.now().strftime('%A, %B %d • %I:%M %p')} CST")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Corn Front", "$4.48", "+0.06")
    col2.metric("Soy Front", "$10.12", "-0.09")
    col3.metric("Grain on Hand", "186k bu", "")
    col4.metric("Open Contracts", "3 remaining", "")

    st.subheader("Quick Weather")
    weather_df = mock_weather()
    st.dataframe(weather_df, use_container_width=True, hide_index=True)

    st.subheader("Markets Snapshot")
    st.dataframe(mock_markets(), use_container_width=True, hide_index=True)

# Markets
elif page == "Markets":
    st.title("Grain Markets")
    st.info("Live futures will replace mock data. Continuous front-month + nearby contracts with automatic roll logic.")
    st.dataframe(mock_markets(), use_container_width=True, hide_index=True)

    # Simple chart placeholder
    chart_data = pd.DataFrame({
        "Day": pd.date_range(end=datetime.today(), periods=14),
        "Corn": [4.3 + random.uniform(-0.1, 0.15) for _ in range(14)],
        "Soy": [10.0 + random.uniform(-0.2, 0.2) for _ in range(14)],
    })
    fig = px.line(chart_data, x="Day", y=["Corn", "Soy"], title="Recent Futures Trend")
    st.plotly_chart(fig, use_container_width=True)

# Weather
elif page == "Weather":
    st.title("Weather")
    st.dataframe(mock_weather(), use_container_width=True, hide_index=True)
    st.caption("Local + key production regions. Open-Meteo integration coming next.")

# Inventory & Contracts
elif page == "Inventory & Contracts":
    st.title("Inventory & Contracts")

    st.subheader("Grain on Hand")
    inv = pd.DataFrame({
        "Commodity": ["Corn", "Soybeans", "Wheat", "Canola"],
        "Bushels": [92000, 61000, 28000, 5000],
        "Estimated Value": ["$412k", "$618k", "$156k", "$28k"]
    })
    st.dataframe(inv, use_container_width=True, hide_index=True)

    st.subheader("Contracts in Delivery")
    contracts = pd.DataFrame({
        "Buyer": ["Elevator A", "Elevator B", "Direct"],
        "Commodity": ["Corn", "Soybeans", "Wheat"],
        "Remaining": ["18,000 bu", "12,500 bu", "6,000 bu"],
        "Window": ["Dec–Jan", "Jan", "Feb"],
        "Progress": ["62%", "45%", "20%"]
    })
    st.dataframe(contracts, use_container_width=True, hide_index=True)

# Prepay
elif page == "Prepay":
    st.title("Prepaid Inputs")
    st.caption("Balances will sync from QuickBooks exports or manual adjustments. Ops Center applications can reduce these.")

    prepay = pd.DataFrame({
        "Category": ["Fertilizer", "Seed", "Chemical", "Fuel"],
        "Starting $": [185000, 92000, 41000, 28000],
        "Remaining $": [142000, 88000, 31000, 19500],
        "% Remaining": ["77%", "96%", "76%", "70%"]
    })
    st.dataframe(prepay, use_container_width=True, hide_index=True)

    st.subheader("Log an Application (manual for now)")
    with st.form("adjust"):
        cat = st.selectbox("Category", ["Fertilizer", "Seed", "Chemical", "Fuel"])
        amount = st.number_input("Amount used ($)", min_value=0.0, step=100.0)
        submitted = st.form_submit_button("Record")
        if submitted:
            st.success(f"Recorded ${amount:,.0f} used from {cat}. (Will persist once we add storage.)")

st.sidebar.markdown("---")
st.sidebar.caption("Prototype • Montgomery Farm")
