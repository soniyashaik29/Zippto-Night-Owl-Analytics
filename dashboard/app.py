
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

# Dataset location
PROJECT_PATH = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_PATH / "data" / "processed" / "orders_cleaned.csv"

# Load data
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

st.title("🌙 Zippto Night Owl Analytics")
st.subheader("Are late-night orders making or losing money?")
st.caption("Business Performance Analysis | 2026")

if not DATA_FILE.exists():
    st.error(f"Dataset not found: {DATA_FILE}")
    st.stop()

df = load_data()

# Sidebar
st.sidebar.title("Dashboard Filters")

selected_city = st.sidebar.selectbox(
    "Select City",
    ["All Cities", "Bengaluru", "Gurugram", "Hyderabad", "Mumbai"]
)

st.sidebar.info("Night period: 12 AM – 4 AM IST")

# Business overview
st.header("Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Cleaned Orders", f"{len(df):,}")
c2.metric("Night Orders", "29,343")
c3.metric("Night Order Share", "16.89%")
c4.metric("Night CM / Order", "₹-22.78")

st.divider()

# Day vs Night
st.header("Day vs Night Profitability")

profit_df = pd.DataFrame({
    "Period": ["Day", "Night"],
    "Contribution per Order": [97.17, -22.78],
    "Final Contribution": [14030313.76, -668313.43]
})

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        profit_df,
        x="Period",
        y="Contribution per Order",
        title="Contribution per Order (₹)",
        text_auto=".2f"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        profit_df,
        x="Period",
        y="Final Contribution",
        title="Final Contribution (₹)",
        text_auto=".2s"
    )
    st.plotly_chart(fig, use_container_width=True)

st.error("Night operations lost ₹6.68 lakh after night-store costs.")

st.divider()

# City-wise GMV
st.header("City-wise Net GMV Since Launch")

city_gmv = pd.DataFrame({
    "City": ["Bengaluru", "Gurugram", "Hyderabad", "Mumbai"],
    "Net GMV": [
        32091202.91,
        16988364.42,
        16775099.24,
        29137953.11
    ]
})

if selected_city != "All Cities":
    city_gmv = city_gmv[city_gmv["City"] == selected_city]

fig = px.bar(
    city_gmv,
    x="City",
    y="Net GMV",
    color="City",
    title="Net GMV by City (₹)",
    text_auto=".2s"
)
st.plotly_chart(fig, use_container_width=True)

# City-wise night profitability
st.header("Night Profitability by City")

city_profit = pd.DataFrame({
    "City": ["Bengaluru", "Gurugram", "Hyderabad", "Mumbai"],
    "Night Orders": [10070, 5239, 5061, 8973],
    "Final Contribution": [
        -27015.72, -274579.95, -273096.17, -93621.58
    ],
    "Contribution per Order": [-2.68, -52.41, -53.96, -10.43]
})

if selected_city != "All Cities":
    city_profit = city_profit[
        city_profit["City"] == selected_city
    ]

fig = px.bar(
    city_profit,
    x="City",
    y="Final Contribution",
    color="City",
    title="Night Contribution by City (₹)",
    text_auto=".2s"
)
st.plotly_chart(fig, use_container_width=True)

st.dataframe(city_profit, use_container_width=True)

st.divider()

# Customer behavior
st.header("Customer Behavior")

c1, c2, c3 = st.columns(3)

c1.metric("Day AOV", "₹575.30")
c2.metric("Night AOV", "₹475.08")
c3.metric("Night Repeat Rate", "85.72%")

# Experiment
st.header("Free Delivery Experiment")

experiment_df = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Assigned Users": [20902, 21098],
    "Night Orders": [13589, 15754],
    "Orders per User": [0.650129, 0.746706]
})

fig = px.bar(
    experiment_df,
    x="Group",
    y="Orders per User",
    color="Group",
    title="Night Orders per Assigned User",
    text_auto=".3f"
)

st.plotly_chart(fig, use_container_width=True)

st.success(
    "Free delivery increased night orders per assigned user by 14.86%. "
    "The difference was statistically significant (p < 0.001)."
)

st.divider()

# Operations
st.header("Operational Performance")

st.subheader("Operational Performance")

op1, op2, op3 = st.columns(3)

op1.metric("On-Time Delivery", "68.90%")
op2.metric("Refund Rate", "3.10%")
op3.metric("Night Operating Loss", "₹6.68 lakh")

# Data quality
st.header("Data Quality")

quality_df = pd.DataFrame({
    "Metric": [
        "Original Raw Rows",
        "Exact Duplicate Rows Removed",
        "Final Unique Orders",
        "Raw UTC Timestamp Rows"
    ],
    "Value": [340249, 1133, 336547, 102224]
})

st.dataframe(quality_df, use_container_width=True)

st.caption("Zippto Night Owl | Data Analytics Project | 2026")
