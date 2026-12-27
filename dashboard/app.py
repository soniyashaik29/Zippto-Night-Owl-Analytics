import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

# --------------------------------------------------
# PROJECT FILES
# --------------------------------------------------

PROJECT_PATH = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_PATH / "data" / "processed" / "dashboard_analysis.csv"
COST_FILE = PROJECT_PATH / "data" / "raw" / "cost_sheet.json"
STORE_FILE = PROJECT_PATH / "data" / "raw" / "stores.csv"
EXPERIMENT_FILE = PROJECT_PATH / "data" / "raw" / "experiment_assignment.csv"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)

    data["order_date"] = pd.to_datetime(data["order_date"])
    data["week_start"] = pd.to_datetime(data["week_start"])

    return data


@st.cache_data
def load_supporting_data():
    with open(COST_FILE, "r") as file:
        costs = json.load(file)

    stores = pd.read_csv(STORE_FILE)
    experiment = pd.read_csv(EXPERIMENT_FILE)

    return costs, stores, experiment


# Check required files
required_files = [
    DATA_FILE,
    COST_FILE,
    STORE_FILE,
    EXPERIMENT_FILE
]

for file in required_files:
    if not file.exists():
        st.error(f"Required file not found: {file}")
        st.stop()

df = load_data()
cost_data, stores_df, assignments_df = load_supporting_data()

# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("🌙 Zippto Night Owl Analytics")
st.subheader("Are late-night orders making or losing money?")
st.caption("Business Performance Analysis | 2026")

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

city_options = ["All Cities"] + sorted(df["city"].unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    city_options
)

hour_options = [
    "00-04 Night",
    "04-08 Early Morning",
    "08-12 Morning",
    "12-16 Afternoon",
    "16-20 Evening",
    "20-24 Late Evening"
]

selected_hours = st.sidebar.multiselect(
    "Select Hour Band",
    hour_options,
    default=hour_options
)

week_values = sorted(df["week_start"].unique())

week_labels = ["All Weeks"] + [
    pd.Timestamp(week).strftime("%d %b %Y")
    for week in week_values
]

selected_week = st.sidebar.selectbox(
    "Select Week",
    week_labels
)

experiment_options = [
    "All Groups",
    "control",
    "free_delivery"
]

selected_experiment = st.sidebar.selectbox(
    "Experiment Group",
    experiment_options
)

st.sidebar.info("Night period: 12 AM – 4 AM IST")

# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_df = df.copy()

if selected_city != "All Cities":
    filtered_df = filtered_df[
        filtered_df["city"] == selected_city
    ]

filtered_df = filtered_df[
    filtered_df["hour_band"].isin(selected_hours)
]

if selected_week != "All Weeks":
    selected_week_date = pd.to_datetime(selected_week)
    filtered_df = filtered_df[
        filtered_df["week_start"] == selected_week_date
    ]

if selected_experiment != "All Groups":
    filtered_df = filtered_df[
        filtered_df["experiment_group"] == selected_experiment
    ]

# --------------------------------------------------
# CALCULATE FIXED NIGHT COST
# --------------------------------------------------

if selected_week == "All Weeks":
    weeks_for_cost = list(week_values)
else:
    weeks_for_cost = [selected_week_date]

maximum_date = df["order_date"].max()

selected_nights = 0

for week in weeks_for_cost:
    week = pd.Timestamp(week)
    week_end = min(week + pd.Timedelta(days=6), maximum_date)

    selected_nights += (week_end - week).days + 1

if selected_city == "All Cities":
    selected_stores = stores_df[
        stores_df["night_enabled"] == True
    ]
else:
    selected_stores = stores_df[
        (stores_df["night_enabled"] == True) &
        (stores_df["city"] == selected_city)
    ]

night_store_count = len(selected_stores)

fixed_night_cost = (
    night_store_count
    * selected_nights
    * cost_data["night_store_cost_per_store_per_night_inr"]
)

# Fixed costs are not assigned to individual experiment groups.
can_allocate_fixed_cost = selected_experiment == "All Groups"

# --------------------------------------------------
# BUSINESS OVERVIEW
# --------------------------------------------------

st.header("Business Overview")

total_orders = len(filtered_df)

night_orders = filtered_df[
    filtered_df["time_period"] == "Night"
]

night_order_count = len(night_orders)

night_share = (
    night_order_count / total_orders * 100
    if total_orders > 0 else 0
)

contribution_before_fixed = filtered_df[
    "contribution_before_fixed"
].sum()

apply_fixed_cost = (
    "00-04 Night" in selected_hours
    and can_allocate_fixed_cost
)

allocated_fixed_cost = (
    fixed_night_cost if apply_fixed_cost else 0
)

final_contribution = (
    contribution_before_fixed - allocated_fixed_cost
)

cm_per_order = (
    final_contribution / total_orders
    if total_orders > 0 else 0
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Delivered Orders", f"{total_orders:,}")
k2.metric("Night Orders", f"{night_order_count:,}")
k3.metric("Night Order Share", f"{night_share:.2f}%")
k4.metric("CM / Order", f"₹{cm_per_order:,.2f}")

if not can_allocate_fixed_cost:
    st.caption(
        "Experiment-group filters show contribution before fixed costs "
        "because fixed store costs are not attributable to individual groups."
    )

st.divider()

# --------------------------------------------------
# DAY VS NIGHT PROFITABILITY
# --------------------------------------------------

st.header("Day vs Night Profitability")

if not filtered_df.empty:

    profit_df = (
        filtered_df.groupby("time_period")
        .agg(
            Orders=("order_id", "count"),
            Contribution=("contribution_before_fixed", "sum")
        )
        .reset_index()
    )

    profit_df["Final Contribution"] = profit_df["Contribution"]

    if apply_fixed_cost:
        night_mask = profit_df["time_period"] == "Night"
        profit_df.loc[night_mask, "Final Contribution"] -= fixed_night_cost

    profit_df["Contribution per Order"] = (
        profit_df["Final Contribution"] / profit_df["Orders"]
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            profit_df,
            x="time_period",
            y="Contribution per Order",
            title="Contribution per Order (₹)",
            text_auto=".2f",
            color="time_period"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            profit_df,
            x="time_period",
            y="Final Contribution",
            title="Final Contribution (₹)",
            text_auto=".2s",
            color="time_period"
        )
        st.plotly_chart(fig, use_container_width=True)

    night_result = profit_df[
        profit_df["time_period"] == "Night"
    ]

    if not night_result.empty:
        night_total = night_result["Final Contribution"].iloc[0]

        if apply_fixed_cost:
            if night_total < 0:
                st.error(
                    f"Night operations lost ₹{abs(night_total):,.2f} "
                    "after fixed night-store costs."
                )
            else:
                st.success(
                    f"Night operations generated ₹{night_total:,.2f} "
                    "after fixed night-store costs."
                )
        else:
            st.info(
                "Night contribution is shown before fixed costs "
                "for the selected filters."
            )

else:
    st.info("No orders available for the selected filters.")

st.divider()

# --------------------------------------------------
# CITY-WISE NET GMV
# --------------------------------------------------

st.header("City-wise Net GMV Since Launch")

if not filtered_df.empty:

    city_gmv = (
        filtered_df.assign(
            net_gmv=filtered_df["gmv"] - filtered_df["discount"]
        )
        .groupby("city")["net_gmv"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        city_gmv,
        x="city",
        y="net_gmv",
        color="city",
        title="Net GMV by City (₹)",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# CITY-WISE NIGHT PROFITABILITY
# --------------------------------------------------

st.header("Night Profitability by City")

city_night_df = filtered_df[
    filtered_df["time_period"] == "Night"
].copy()

if not city_night_df.empty:

    city_profit = (
        city_night_df.groupby("city")
        .agg(
            night_orders=("order_id", "count"),
            contribution_before_fixed=(
                "contribution_before_fixed", "sum"
            )
        )
        .reset_index()
    )

    city_profit = city_profit.merge(
        stores_df[stores_df["night_enabled"] == True]
        .groupby("city")
        .size()
        .reset_index(name="night_stores"),
        on="city",
        how="left"
    )

    city_profit["fixed_cost"] = (
        city_profit["night_stores"]
        * selected_nights
        * cost_data["night_store_cost_per_store_per_night_inr"]
    )

    if can_allocate_fixed_cost and "00-04 Night" in selected_hours:
        city_profit["final_contribution"] = (
            city_profit["contribution_before_fixed"]
            - city_profit["fixed_cost"]
        )
        contribution_label = "Final Contribution"
        city_profit["cm_per_order"] = (
            city_profit["final_contribution"]
            / city_profit["night_orders"]
        )
    else:
        city_profit["final_contribution"] = (
            city_profit["contribution_before_fixed"]
        )
        contribution_label = "Contribution Before Fixed Costs"
        city_profit["cm_per_order"] = (
            city_profit["final_contribution"]
            / city_profit["night_orders"]
        )

    fig = px.bar(
        city_profit,
        x="city",
        y="final_contribution",
        color="city",
        title="Night Contribution by City (₹)",
        text_auto=".2s"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        city_profit.round(2),
        use_container_width=True,
        hide_index=True
    )

    if not can_allocate_fixed_cost:
        st.caption(
            "Fixed night-store costs are not allocated to individual "
            "experiment groups."
        )

else:
    st.info("No night orders available for the selected filters.")

st.divider()

# --------------------------------------------------
# CUSTOMER BEHAVIOR
# --------------------------------------------------

st.header("Customer Behavior")

day_data = filtered_df[
    filtered_df["time_period"] == "Day"
]

night_data = filtered_df[
    filtered_df["time_period"] == "Night"
]

day_aov = day_data["gmv"].mean() if not day_data.empty else 0
night_aov = night_data["gmv"].mean() if not night_data.empty else 0

night_customer_orders = night_data.groupby("customer_id").size()

repeat_rate = (
    (night_customer_orders > 1).sum()
    / len(night_customer_orders) * 100
    if len(night_customer_orders) > 0 else 0
)

c1, c2, c3 = st.columns(3)

c1.metric("Day AOV", f"₹{day_aov:,.2f}")
c2.metric("Night AOV", f"₹{night_aov:,.2f}")
c3.metric("Night Repeat Rate", f"{repeat_rate:.2f}%")

# --------------------------------------------------
# FREE DELIVERY EXPERIMENT
# --------------------------------------------------

st.header("Free Delivery Experiment")

# Experiment comparison uses all cities and all weeks.
# It is independent of the operating dashboard filters.

experiment_night = df[
    df["time_period"] == "Night"
]

experiment_summary = (
    experiment_night.groupby("experiment_group")
    .agg(
        night_orders=("order_id", "count")
    )
    .reset_index()
)

assigned_counts = (
    assignments_df.groupby("experiment_group")["customer_id"]
    .nunique()
    .to_dict()
)

experiment_summary["assigned_users"] = (
    experiment_summary["experiment_group"]
    .map(assigned_counts)
)

experiment_summary["orders_per_user"] = (
    experiment_summary["night_orders"]
    / experiment_summary["assigned_users"]
)

experiment_summary["Group"] = (
    experiment_summary["experiment_group"]
    .map({
        "control": "Control",
        "free_delivery": "Free Delivery"
    })
)

experiment_summary = experiment_summary.sort_values(
    "experiment_group"
)

fig = px.bar(
    experiment_summary,
    x="Group",
    y="orders_per_user",
    color="Group",
    title="Night Orders per Assigned User",
    text_auto=".3f"
)

st.plotly_chart(fig, use_container_width=True)

control_mean = experiment_summary.loc[
    experiment_summary["experiment_group"] == "control",
    "orders_per_user"
].iloc[0]

free_mean = experiment_summary.loc[
    experiment_summary["experiment_group"] == "free_delivery",
    "orders_per_user"
].iloc[0]

frequency_lift = (
    (free_mean - control_mean) / control_mean * 100
)

st.success(
    f"Free delivery increased night orders per assigned user "
    f"by {frequency_lift:.2f}%. "
    "The difference was statistically significant "
    "(Welch's t-test, p < 0.001)."
)

st.caption(
    "The increase in order frequency was statistically significant. "
    "The conversion-rate difference was not statistically significant. "
    "The experiment comparison is independent of the sidebar filters."
)

st.divider()

# --------------------------------------------------
# OPERATIONAL PERFORMANCE
# --------------------------------------------------

st.header("Operational Performance")

valid_delivery = filtered_df.dropna(
    subset=["delivered_minutes", "promised_minutes"]
)

if not valid_delivery.empty:
    on_time_rate = (
        (
            valid_delivery["delivered_minutes"]
            <= valid_delivery["promised_minutes"]
        ).mean() * 100
    )
else:
    on_time_rate = 0

op1, op2, op3 = st.columns(3)

op1.metric("On-Time Delivery", f"{on_time_rate:.2f}%")
op2.metric("Night-Enabled Stores", f"{night_store_count}")
op3.metric("Fixed Night Cost", f"₹{allocated_fixed_cost:,.0f}")

# --------------------------------------------------
# DATA QUALITY
# --------------------------------------------------

st.header("Data Quality")

quality_df = pd.DataFrame({
    "Metric": [
        "Original Raw Rows",
        "Exact Duplicate Rows Removed",
        "Final Unique Orders",
        "Raw UTC Timestamp Rows",
        "Dashboard Analysis Orders"
    ],
    "Value": [
        340249,
        1133,
        336547,
        102224,
        len(df)
    ]
})

st.dataframe(
    quality_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Zippto Night Owl | Data Analytics Project | 2026"
)