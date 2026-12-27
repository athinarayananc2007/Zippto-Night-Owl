
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Late-Night Delivery Business Intelligence")
st.caption("India AI Open | Round 2 | Data Analyst Build")

# Load dataset
file_path = Path(__file__).parent / "data_processed" / "cleaned_orders.csv"

if file_path.exists():
    df = pd.read_csv(file_path)
    st.success(f"Dataset loaded: {len(df):,} records")
else:
    df = pd.DataFrame()
    st.error("cleaned_orders.csv not found. Check data_processed folder.")

st.divider()

# Executive overview
st.header("Executive Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Delivered Orders", "317,851")
c2.metric("Orders Since Launch", "173,726")
c3.metric("Night Orders", "29,343")
c4.metric("Night Order Share", "16.89%")

st.divider()

# City GMV
st.header("City-wise Net GMV")

city_data = pd.DataFrame({
    "City": ["Bengaluru", "Mumbai", "Gurugram", "Hyderabad"],
    "Net GMV": [
        32123933.74,
        29164165.49,
        17017463.66,
        16815913.52
    ]
})

fig = px.bar(
    city_data,
    x="City",
    y="Net GMV",
    color="City",
    text_auto=".2s",
    title="Net GMV by City"
)

st.plotly_chart(fig, use_container_width=True)

# Day and Night
st.header("Day vs Night Performance")

performance = pd.DataFrame({
    "Metric": [
        "Average GMV",
        "On-time Delivery %",
        "Refund Rate %",
        "Contribution per Order"
    ],
    "Day": [573.82, 66.58, 1.81, 97.17],
    "Night": [473.80, 80.31, 2.72, -21.52]
})

st.dataframe(
    performance,
    use_container_width=True,
    hide_index=True
)

fig = px.bar(
    performance,
    x="Metric",
    y=["Day", "Night"],
    barmode="group",
    title="Day vs Night Business Comparison"
)
st.plotly_chart(fig, use_container_width=True)

# City-level contribution
st.header("Night Contribution by City")

q7 = pd.DataFrame({
    "City": ["Bengaluru", "Gurugram", "Hyderabad", "Mumbai"],
    "Night Orders": [10070, 5239, 5061, 8973],
    "Contribution per Order": [-4.69, -53.49, -54.67, -12.34]
})

st.dataframe(q7, use_container_width=True, hide_index=True)

st.warning(
    "Hyderabad has the most negative city-level night contribution "
    "per order. City-level totals require reconciliation with Q6."
)

# Refund analysis
st.header("Refund Analysis")

refunds = pd.DataFrame({
    "Period": ["Day", "Night"],
    "Refund Rate": [1.81, 2.72]
})

fig = px.bar(
    refunds,
    x="Period",
    y="Refund Rate",
    color="Period",
    title="Refund Rate (%)"
)
st.plotly_chart(fig, use_container_width=True)

# Repeat customers
st.header("Customer Retention")

r1, r2 = st.columns(2)
r1.metric("Night Repeat Rate", "85.72%")
r2.metric("Repeat Night Customers", "7,687")

# Experiment
st.header("Free Delivery Experiment")

experiment = pd.DataFrame({
    "Group": ["Free Delivery", "Control"],
    "Assigned Users": [21098, 20902],
    "Night Orders": [15754, 13589],
    "Orders Per User": [0.7467, 0.6501]
})

st.dataframe(experiment, use_container_width=True, hide_index=True)

st.metric("Free Delivery Experiment Lift", "+14.85%")

# Dataset explorer
st.header("Order Data Explorer")

if not df.empty:
    cities = (
        sorted(df["city"].dropna().unique())
        if "city" in df.columns else []
    )

    if cities:
        selected = st.selectbox("Filter by City", ["All"] + cities)

        if selected != "All":
            display_df = df[df["city"] == selected]
        else:
            display_df = df

        st.dataframe(
            display_df.head(1000),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Order Data",
            display_df.to_csv(index=False),
            "zippto_orders.csv",
            "text/csv"
        )

st.divider()
st.caption("Zippto Night Owl | Final Business Analytics Dashboard")
