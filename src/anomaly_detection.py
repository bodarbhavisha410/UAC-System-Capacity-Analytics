
import pandas as pd
import numpy as np


ANALYSIS_COLUMNS = {
    "care_load": "total_children_under_care",
    "apprehensions": "children_apprehended",
    "transfers": "children_transferred",
    "discharges": "children_discharged",
    "net_intake_pressure": "cbp_net_intake_pressure"
}


def detect_anomalies(df, z_threshold=3, rolling_window=14):
    """
    Detect unusual observations using Z-score
    and rolling IQR methods.
    """

    df = df.copy()

    if "date" not in df.columns:
        raise ValueError("Date column is missing.")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df = df.sort_values("date").reset_index(drop=True)

    for name, column in ANALYSIS_COLUMNS.items():

        if column not in df.columns:
            raise ValueError(
                f"Required column not found: {column}"
            )

        values = pd.to_numeric(df[column], errors="coerce")

        # Z-score anomaly detection
        mean_value = values.mean()
        std_value = values.std()

        if pd.isna(std_value) or std_value == 0:
            z_scores = pd.Series(0.0, index=df.index)
        else:
            z_scores = (values - mean_value) / std_value

        df[f"{name}_z_score"] = z_scores

        df[f"{name}_z_anomaly"] = (
            z_scores.abs() > z_threshold
        ).fillna(False)

        # Rolling IQR anomaly detection
        rolling = values.rolling(
            window=rolling_window,
            min_periods=7
        )

        q1 = rolling.quantile(0.25)
        q3 = rolling.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        df[f"{name}_iqr_anomaly"] = (
            (values < lower_bound) |
            (values > upper_bound)
        ).fillna(False)

        # Combined anomaly flag
        df[f"{name}_anomaly"] = (
            df[f"{name}_z_anomaly"] |
            df[f"{name}_iqr_anomaly"]
        )

    anomaly_columns = [
        f"{name}_anomaly"
        for name in ANALYSIS_COLUMNS
    ]

    df["total_anomaly_flags"] = (
        df[anomaly_columns].sum(axis=1)
    )

    df["potential_stress_period"] = (
        df["care_load_anomaly"] |
        df["net_intake_pressure_anomaly"]
    )

    return df


def summarize_anomalies(df):
    """
    Generate a summary of detected anomalies.
    """

    summary = []

    for name, column in ANALYSIS_COLUMNS.items():

        anomaly_column = f"{name}_anomaly"

        if anomaly_column not in df.columns:
            raise ValueError(
                f"Run detect_anomalies() first. "
                f"Missing: {anomaly_column}"
            )

        summary.append({
            "Metric": name,
            "Total Records": len(df),
            "Anomaly Count": int(
                df[anomaly_column].sum()
            ),
            "Anomaly Percentage": round(
                df[anomaly_column].mean() * 100, 2
            )
        })

    return pd.DataFrame(summary)


def extract_stress_periods(df):
    """
    Extract dates flagged as potential stress periods.
    """

    if "potential_stress_period" not in df.columns:
        raise ValueError(
            "Run detect_anomalies() before extracting stress periods."
        )

    stress_periods = df.loc[
        df["potential_stress_period"],
        ["date", "total_children_under_care",
         "cbp_net_intake_pressure", "total_anomaly_flags"]
    ].copy()

    return stress_periods.reset_index(drop=True)
