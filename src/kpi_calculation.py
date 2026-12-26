
import pandas as pd


KPI_COLUMNS = {
    "Total Children Under Care": "kpi_total_children_under_care",
    "Net Intake Pressure": "kpi_net_intake_pressure",
    "Care Load Volatility Index": "kpi_care_load_volatility_index",
    "Backlog Accumulation Rate": "kpi_backlog_accumulation_rate",
    "Discharge Offset Ratio": "kpi_discharge_offset_ratio"
}


def calculate_kpi_summary(df):
    """
    Generate summary statistics for the five UAC KPIs.
    """

    summary = []

    for kpi_name, column in KPI_COLUMNS.items():

        if column not in df.columns:
            raise ValueError(
                f"Required KPI column not found: {column}"
            )

        values = pd.to_numeric(df[column], errors="coerce").dropna()

        if values.empty:
            summary.append({
                "KPI": kpi_name,
                "Average": None,
                "Minimum": None,
                "Maximum": None,
                "Latest": None
            })
            continue

        summary.append({
            "KPI": kpi_name,
            "Average": round(values.mean(), 2),
            "Minimum": round(values.min(), 2),
            "Maximum": round(values.max(), 2),
            "Latest": round(values.iloc[-1], 2)
        })

    return pd.DataFrame(summary)


def calculate_latest_kpis(df):
    """
    Return the latest available value of each KPI.
    """

    if df.empty:
        raise ValueError("Dataset is empty.")

    latest = df.sort_values("date").iloc[-1]

    results = {}

    for kpi_name, column in KPI_COLUMNS.items():

        if column not in df.columns:
            raise ValueError(
                f"Required KPI column not found: {column}"
            )

        value = pd.to_numeric(
            pd.Series([latest[column]]),
            errors="coerce"
        ).iloc[0]

        results[kpi_name] = (
            None if pd.isna(value) else round(float(value), 2)
        )

    return results
