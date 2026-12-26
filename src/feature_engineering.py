
import pandas as pd
import numpy as np


def create_features(df):
    """
    Create date-based features, operational KPIs,
    and rolling averages for UAC capacity analytics.
    """

    df = df.copy()

    required_columns = [
        "date",
        "children_apprehended",
        "children_in_cbp_custody",
        "children_transferred",
        "children_in_hhs_care",
        "children_discharged"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df = df.sort_values("date").reset_index(drop=True)

    numeric_columns = required_columns[1:]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Date features
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["quarter"] = df["date"].dt.quarter
    df["day_of_week"] = df["date"].dt.day_of_week
    df["day_name"] = df["date"].dt.day_name()

    # Core operational metrics
    df["cbp_net_intake_pressure"] = (
        df["children_apprehended"]
        - df["children_transferred"]
    )

    df["hhs_net_care_pressure"] = (
        df["children_transferred"]
        - df["children_discharged"]
    )

    df["total_children_under_care"] = (
        df["children_in_cbp_custody"]
        + df["children_in_hhs_care"]
    )

    df["care_load_change"] = (
        df["total_children_under_care"].diff()
    )

    # KPI 1: Total Children Under Care
    df["kpi_total_children_under_care"] = (
        df["total_children_under_care"]
    )

    # KPI 2: Net Intake Pressure
    df["kpi_net_intake_pressure"] = (
        df["cbp_net_intake_pressure"]
    )

    # KPI 3: Care Load Volatility Index
    rolling_mean = (
        df["total_children_under_care"]
        .rolling(window=7, min_periods=3)
        .mean()
    )

    rolling_std = (
        df["total_children_under_care"]
        .rolling(window=7, min_periods=3)
        .std()
    )

    df["kpi_care_load_volatility_index"] = (
        rolling_std / rolling_mean.replace(0, np.nan)
    ) * 100

    # KPI 4: Backlog Accumulation Rate
    elapsed_days = (
        df["date"].diff().dt.total_seconds() / 86400
    )

    df["kpi_backlog_accumulation_rate"] = (
        df["care_load_change"] / elapsed_days.replace(0, np.nan)
    )

    # KPI 5: Discharge Offset Ratio
    df["kpi_discharge_offset_ratio"] = (
        df["children_discharged"]
        / df["children_transferred"].replace(0, np.nan)
    )

    # Rolling averages: 7 and 14 observations
    for window in [7, 14]:
        df[f"care_load_rolling_{window}"] = (
            df["total_children_under_care"]
            .rolling(window=window, min_periods=1)
            .mean()
        )

        df[f"net_intake_rolling_{window}"] = (
            df["cbp_net_intake_pressure"]
            .rolling(window=window, min_periods=1)
            .mean()
        )

    return df
