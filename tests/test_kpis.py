
import pandas as pd

from src.data_loader import load_interim_data
from src.feature_engineering import create_features
from src.kpi_calculation import (
    calculate_kpi_summary,
    calculate_latest_kpis
)


def test_feature_engineering():
    df = create_features(load_interim_data())

    assert len(df) > 0
    assert "total_children_under_care" in df.columns
    assert "kpi_net_intake_pressure" in df.columns
    assert "kpi_care_load_volatility_index" in df.columns


def test_kpi_summary():
    df = create_features(load_interim_data())

    summary = calculate_kpi_summary(df)

    assert len(summary) == 5
    assert "KPI" in summary.columns
    assert "Average" in summary.columns
    assert "Minimum" in summary.columns
    assert "Maximum" in summary.columns
    assert "Latest" in summary.columns


def test_latest_kpis():
    df = create_features(load_interim_data())

    latest = calculate_latest_kpis(df)

    assert len(latest) == 5
    assert "Total Children Under Care" in latest
    assert "Net Intake Pressure" in latest
    assert latest["Total Children Under Care"] > 0


def test_total_children_under_care_calculation():
    df = create_features(load_interim_data())

    expected = (
        df["children_in_cbp_custody"]
        + df["children_in_hhs_care"]
    )

    pd.testing.assert_series_equal(
        df["total_children_under_care"],
        expected,
        check_names=False
    )
