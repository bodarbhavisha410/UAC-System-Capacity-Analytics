
from pathlib import Path
import sys

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Project root setup
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_processed_data
from src.feature_engineering import create_features
from src.kpi_calculation import calculate_latest_kpis
from src.forecasting import generate_forecast
from src.anomaly_detection import (
    detect_anomalies,
    summarize_anomalies
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="UAC System Capacity Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

    .main {
        background-color: #0f172a;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    /* KPI Metric Cards */
    div[data-testid="stMetric"] {
        background-color: #1e293b !important;
        border: 1px solid #475569 !important;
        padding: 18px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
    }

    /* KPI Labels */
    div[data-testid="stMetricLabel"] {
        color: #f8fafc !important;
    }

    div[data-testid="stMetricLabel"] p {
        color: #f8fafc !important;
        font-size: 15px !important;
        font-weight: 600 !important;
    }

    /* KPI Values */
    div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 32px !important;
        font-weight: 700 !important;
    }

    /* KPI Delta */
    div[data-testid="stMetricDelta"] {
        color: #cbd5e1 !important;
    }

    /* Headings */
    h1, h2, h3 {
        color: #f8fafc !important;
    }

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_dashboard_data():

    df = load_processed_data()
    df = create_features(df)
    df = detect_anomalies(df)

    return df


try:
    df = load_dashboard_data()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 UAC Analytics")
st.sidebar.caption("System Capacity Monitoring")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "System Overview",
        "Capacity Analytics",
        "Trend Analysis",
        "Forecasting",
        "Stress Monitoring"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Date Range")

min_date = df["date"].min().date()
max_date = df["date"].max().date()

date_range = st.sidebar.date_input(
    "Select analysis period",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, tuple) and len(date_range) == 2:

    start_date, end_date = date_range

    filtered_df = df[
        (df["date"].dt.date >= start_date) &
        (df["date"].dt.date <= end_date)
    ].copy()

else:
    filtered_df = df.copy()


if filtered_df.empty:
    st.warning("No records available for the selected date range.")
    st.stop()


st.sidebar.divider()

st.sidebar.caption(
    f"Available records: {len(df):,}"
)

st.sidebar.caption(
    f"Filtered records: {len(filtered_df):,}"
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("UAC System Capacity Analytics")

st.markdown(
    "### Unaccompanied Alien Children — CBP & HHS Care System"
)

st.caption(
    "Operational monitoring | Capacity analytics | "
    "Trend analysis | Forecasting | Anomaly detection"
)

st.divider()


# --------------------------------------------------
# SYSTEM OVERVIEW
# --------------------------------------------------

if page == "System Overview":

    st.subheader("System Load Overview")

    latest = calculate_latest_kpis(df)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Children Under Care",
        f"{latest['Total Children Under Care']:,.0f}"
    )

    col2.metric(
        "Net Intake Pressure",
        f"{latest['Net Intake Pressure']:,.0f}"
    )

    col3.metric(
        "Care Load Volatility",
        f"{latest['Care Load Volatility Index']:.2f}%"
    )

    col4.metric(
        "Discharge Offset Ratio",
        f"{latest['Discharge Offset Ratio']:.2f}"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("#### CBP and HHS Care Load")

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=filtered_df["date"],
            y=filtered_df["children_in_cbp_custody"],
            mode="lines",
            name="CBP Custody"
        ))

        fig.add_trace(go.Scatter(
            x=filtered_df["date"],
            y=filtered_df["children_in_hhs_care"],
            mode="lines",
            name="HHS Care"
        ))

        fig.update_layout(
            xaxis_title="Date",
            yaxis_title="Children",
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.markdown("#### Total Children Under Care")

        fig = px.area(
            filtered_df,
            x="date",
            y="total_children_under_care",
            title="Combined CBP and HHS Care Load"
        )

        fig.update_layout(
            xaxis_title="Date",
            yaxis_title="Children"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Latest Operational Records")

    st.dataframe(
        filtered_df[
            [
                "date",
                "children_apprehended",
                "children_in_cbp_custody",
                "children_transferred",
                "children_in_hhs_care",
                "children_discharged",
                "total_children_under_care"
            ]
        ].sort_values("date", ascending=False).head(15),
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# CAPACITY ANALYTICS
# --------------------------------------------------

elif page == "Capacity Analytics":

    st.subheader("Advanced Capacity Analytics")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.line(
            filtered_df,
            x="date",
            y="total_children_under_care",
            title="Total Care Load"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.line(
            filtered_df,
            x="date",
            y="care_load_rolling_7",
            title="7-Observation Rolling Average"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Operational Intake and Discharge")

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=filtered_df["date"],
        y=filtered_df["children_apprehended"],
        name="Apprehensions"
    ))

    fig.add_trace(go.Bar(
        x=filtered_df["date"],
        y=filtered_df["children_discharged"],
        name="HHS Discharges"
    ))

    fig.update_layout(
        barmode="group",
        xaxis_title="Date",
        yaxis_title="Children"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### KPI Summary")

    kpi_columns = [
        "kpi_total_children_under_care",
        "kpi_net_intake_pressure",
        "kpi_care_load_volatility_index",
        "kpi_backlog_accumulation_rate",
        "kpi_discharge_offset_ratio"
    ]

    st.dataframe(
        filtered_df[["date"] + kpi_columns].tail(20),
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# TREND ANALYSIS
# --------------------------------------------------

elif page == "Trend Analysis":

    st.subheader("Historical Trend Analysis")

    metric_options = {
        "Total Children Under Care": "total_children_under_care",
        "CBP Custody": "children_in_cbp_custody",
        "HHS Care": "children_in_hhs_care",
        "Apprehensions": "children_apprehended",
        "Transfers": "children_transferred",
        "Discharges": "children_discharged",
        "Net Intake Pressure": "cbp_net_intake_pressure"
    }

    selected_metric = st.selectbox(
        "Select metric",
        list(metric_options.keys())
    )

    selected_column = metric_options[selected_metric]

    fig = px.line(
        filtered_df,
        x="date",
        y=selected_column,
        title=f"{selected_metric} Over Time"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title=selected_metric,
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Monthly Average Care Load")

    monthly_df = (
        filtered_df
        .set_index("date")["total_children_under_care"]
        .resample("ME")
        .mean()
        .reset_index()
    )

    fig = px.bar(
        monthly_df,
        x="date",
        y="total_children_under_care",
        title="Monthly Average Total Care Load"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# FORECASTING
# --------------------------------------------------

elif page == "Forecasting":

    st.subheader("Care Load Forecasting")

    st.info(
        "Forecasts are statistical estimates based on historical "
        "observations, not guaranteed future outcomes."
    )

    forecast_steps = st.slider(
        "Forecast observations",
        min_value=7,
        max_value=60,
        value=30,
        step=1
    )

    if st.button("Generate Forecast", type="primary"):

        with st.spinner("Generating forecast..."):

            try:
                forecast = generate_forecast(
                    df,
                    steps=forecast_steps
                )

                st.success("Forecast generated successfully.")

                fig = go.Figure()

                fig.add_trace(go.Scatter(
                    x=df["date"],
                    y=df["total_children_under_care"],
                    mode="lines",
                    name="Historical Care Load"
                ))

                fig.add_trace(go.Scatter(
                    x=forecast["forecast_date"],
                    y=forecast[
                        "forecasted_total_children_under_care"
                    ],
                    mode="lines+markers",
                    name="Forecast"
                ))

                fig.add_trace(go.Scatter(
                    x=forecast["forecast_date"],
                    y=forecast["upper_confidence_bound"],
                    mode="lines",
                    line=dict(width=0),
                    showlegend=False
                ))

                fig.add_trace(go.Scatter(
                    x=forecast["forecast_date"],
                    y=forecast["lower_confidence_bound"],
                    mode="lines",
                    fill="tonexty",
                    name="Confidence Interval"
                ))

                fig.update_layout(
                    title="Historical and Forecasted Care Load",
                    xaxis_title="Date",
                    yaxis_title="Children",
                    hovermode="x unified"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                st.markdown("#### Forecast Results")

                st.dataframe(
                    forecast,
                    use_container_width=True,
                    hide_index=True
                )

            except Exception as error:
                st.error(f"Forecast generation failed: {error}")


# --------------------------------------------------
# STRESS MONITORING
# --------------------------------------------------

elif page == "Stress Monitoring":

    st.subheader("Anomaly and Potential Stress Monitoring")

    anomaly_summary = summarize_anomalies(filtered_df)

    st.markdown("#### Anomaly Summary")

    st.dataframe(
        anomaly_summary,
        use_container_width=True,
        hide_index=True
    )

    stress_df = filtered_df[
        filtered_df["potential_stress_period"]
    ]

    st.metric(
        "Potential Stress Period Records",
        f"{len(stress_df):,}"
    )

    st.markdown("#### Potential Stress Periods")

    if not stress_df.empty:

        fig = px.scatter(
            filtered_df,
            x="date",
            y="total_children_under_care",
            color="potential_stress_period",
            color_discrete_map={
                True: "red",
                False: "blue"
            },
            title="Care Load and Potential Stress Flags"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            stress_df[
                [
                    "date",
                    "total_children_under_care",
                    "cbp_net_intake_pressure",
                    "total_anomaly_flags"
                ]
            ].sort_values("date", ascending=False),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success(
            "No potential stress flags in the selected date range."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "UAC System Capacity Analytics | Project #5 | "
    "Analytical decision-support tool"
)

st.caption(
    "Aggregated historical data only. "
    "Statistical indicators do not establish actual facility capacity."
)
