
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

import sqlite3
from datetime import datetime

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NEXUS | AI Business Monitor",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_PATH = BASE_DIR / "reports" / "day2_anomaly_report.xlsx"


# ==================================================
# CUSTOM CSS
# ==================================================


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #AAB8CC;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #17243A, #111827);
    border: 1px solid #263B58;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

[data-testid="stMetricDelta"] {
    color: #2DD4BF !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #263449;
    border-radius: 12px;
}

hr {
    border-color: #263449;
}

.stButton button, .stDownloadButton button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 8px;
}

.stButton button:hover, .stDownloadButton button:hover {
    background: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    data = pd.read_excel(
        REPORT_PATH,
        sheet_name="All Results"
    )

    data["date"] = pd.to_datetime(data["date"])

    return data


try:
    df = load_data()

except Exception as e:
    st.error(f"Unable to load the Day 2 report: {e}")
    st.stop()


# ==================================================
# NORMALIZE BOOLEAN COLUMNS
# ==================================================

boolean_columns = [
    "statistical_anomaly",
    "ml_anomaly",
    "final_anomaly"
]

for col in boolean_columns:

    if col in df.columns:

        df[col] = (
            df[col]
            .astype(str)
            .str.lower()
            .map({
                "true": True,
                "false": False
            })
            .fillna(False)
            .astype(bool)
        )


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.markdown("## 📊 NEXUS")
st.sidebar.caption("AI BUSINESS MONITOR")
st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")

start_date = st.sidebar.date_input(
    "Start date",
    value=df["date"].min().date(),
    format="YYYY/MM/DD"
)

end_date = st.sidebar.date_input(
    "End date",
    value=df["date"].max().date(),
    format="YYYY/MM/DD"
)

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()


filtered_df = df[
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
].copy()


if filtered_df.empty:
    st.warning("No data available for this date range.")
    st.stop()


st.sidebar.divider()

st.sidebar.caption(
    "Powered by Python • Pandas • Scikit-learn"
)


# ==================================================
# DASHBOARD HEADER
# ==================================================

st.markdown(
    "<h1>Business Intelligence Center</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "AI-powered sales monitoring and anomaly intelligence"
)

st.divider()


# ==================================================
# KPI CALCULATIONS
# ==================================================

revenue = filtered_df["revenue"].sum()
orders = filtered_df["orders"].sum()
traffic = filtered_df["traffic"].sum()
refunds = filtered_df["refunds"].sum()

anomalies = int(
    filtered_df["final_anomaly"].sum()
)

conversion = (
    orders / traffic * 100
    if traffic else 0
)

refund_rate = (
    refunds / orders * 100
    if orders else 0
)


# ==================================================
# KPI CARDS
# ==================================================

st.markdown("### Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "💰 Total Revenue",
    f"₹{revenue:,.0f}"
)

c2.metric(
    "📦 Total Orders",
    f"{orders:,.0f}"
)

c3.metric(
    "🎯 Conversion Rate",
    f"{conversion:.2f}%"
)

c4.metric(
    "🚨 Anomalies",
    anomalies
)

c5, c6 = st.columns(2)

c5.metric(
    "👥 Total Traffic",
    f"{traffic:,}"
)

c6.metric(
    "↩️ Refund Rate",
    f"{refund_rate:.2f}%"
)

st.divider()


# ==================================================
# REVENUE TREND
# ==================================================

st.markdown("### 📈 Revenue Intelligence")

fig = px.area(
    filtered_df,
    x="date",
    y="revenue",
    template="plotly_white",
    markers=True
)

fig.update_traces(
    line=dict(
        color="#756448",
        width=3
    ),
    fillcolor="rgba(117,100,72,0.15)"
)

fig.update_layout(
    paper_bgcolor="#F5F0E6",
    plot_bgcolor="#FFFDF7",
    font_color="#292820",
    margin=dict(
        l=10,
        r=10,
        t=25,
        b=10
    ),
    xaxis_title="Date",
    yaxis_title="Revenue (₹)",
    hovermode="x unified"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==================================================
# SECONDARY CHARTS
# ==================================================

left, right = st.columns(2)


# ORDERS TREND

with left:

    st.markdown("### 📦 Orders Trend")

    fig_orders = px.bar(
        filtered_df,
        x="date",
        y="orders",
        template="plotly_white"
    )

    fig_orders.update_traces(
        marker_color="#647B57"
    )

    fig_orders.update_layout(
        paper_bgcolor="#F5F0E6",
        plot_bgcolor="#FFFDF7",
        font_color="#292820",
        margin=dict(
            l=10,
            r=10,
            t=20,
            b=10
        ),
        xaxis_title="Date",
        yaxis_title="Orders"
    )

    st.plotly_chart(
        fig_orders,
        use_container_width=True
    )


# REFUND MONITORING

with right:

    st.markdown("### ↩️ Refund Monitoring")

    fig_refunds = px.line(
        filtered_df,
        x="date",
        y="refunds",
        template="plotly_white",
        markers=True
    )

    fig_refunds.update_traces(
        line=dict(
            color="#B77946",
            width=3
        )
    )

    fig_refunds.update_layout(
        paper_bgcolor="#F5F0E6",
        plot_bgcolor="#FFFDF7",
        font_color="#292820",
        margin=dict(
            l=10,
            r=10,
            t=20,
            b=10
        ),
        xaxis_title="Date",
        yaxis_title="Refunds"
    )

    st.plotly_chart(
        fig_refunds,
        use_container_width=True
    )


st.divider()


# ==================================================
# ANOMALY INTELLIGENCE CENTER
# ==================================================

st.markdown("## 🚨 Anomaly Intelligence Center")

anomaly_df = filtered_df[
    filtered_df["final_anomaly"]
].copy()


if not anomaly_df.empty:

    st.warning(
        f"{len(anomaly_df)} unusual records require investigation."
    )

    display_cols = [
        "date",
        "revenue",
        "orders",
        "refunds",
        "statistical_anomaly",
        "ml_anomaly",
        "anomaly_reason"
    ]

    st.dataframe(
        anomaly_df[display_cols],
        use_container_width=True,
        hide_index=True
    )

    csv = anomaly_df[display_cols].to_csv(
        index=False
    )

    st.download_button(
        "⬇ Download Anomaly Report",
        data=csv,
        file_name="nexus_anomaly_report.csv",
        mime="text/csv"
    )

else:

    st.success(
        "No anomalies detected in this period."
    )


# ==================================================
# DETECTION METHOD SUMMARY
# ==================================================

st.divider()

st.markdown("### 🧠 Detection Method Summary")

a, b, c = st.columns(3)

a.metric(
    "Statistical Flags",
    int(filtered_df["statistical_anomaly"].sum())
)

b.metric(
    "Machine Learning Flags",
    int(filtered_df["ml_anomaly"].sum())
)

c.metric(
    "Combined Alerts",
    anomalies
)


# ==================================================
# ALL RECORDS
# ==================================================

with st.expander("View all sales records"):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# ==================================================
# FOOTER
# ==================================================

st.caption(
    "NEXUS AI Business Monitor | Portfolio Project | "
    "Built with Python, Streamlit, Pandas and Scikit-learn"
)
