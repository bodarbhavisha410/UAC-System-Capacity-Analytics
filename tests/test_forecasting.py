
import numpy as np

from src.data_loader import load_processed_data
from src.forecasting import generate_forecast
from src.evaluation import (
    calculate_metrics,
    calculate_confidence_interval_coverage
)


def test_forecast_generation():
    df = load_processed_data()

    forecast = generate_forecast(df, steps=5)

    assert len(forecast) == 5

    required_columns = [
        "forecast_date",
        "forecasted_total_children_under_care",
        "lower_confidence_bound",
        "upper_confidence_bound"
    ]

    for column in required_columns:
        assert column in forecast.columns


def test_forecast_values_are_numeric():
    df = load_processed_data()

    forecast = generate_forecast(df, steps=5)

    values = forecast[
        "forecasted_total_children_under_care"
    ]

    assert np.isfinite(values).all()


def test_forecast_confidence_bounds():
    df = load_processed_data()

    forecast = generate_forecast(df, steps=5)

    assert (
        forecast["lower_confidence_bound"]
        <= forecast["upper_confidence_bound"]
    ).all()


def test_evaluation_metrics():
    actual = [100, 120, 130, 140, 150]
    predicted = [102, 118, 132, 138, 148]

    metrics = calculate_metrics(actual, predicted)

    assert metrics["MAE"] == 2.0
    assert metrics["RMSE"] == 2.0
    assert metrics["MAPE"] > 0


def test_confidence_interval_coverage():
    actual = [100, 120, 130]

    coverage = calculate_confidence_interval_coverage(
        actual,
        [90, 110, 120],
        [110, 130, 140]
    )

    assert coverage == 100.0
