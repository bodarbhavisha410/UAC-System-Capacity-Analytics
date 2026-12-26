
from pathlib import Path
import joblib
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "models" / "uac_arima_model.joblib"


def load_forecasting_model(model_path=MODEL_PATH):
    """
    Load the saved ARIMA forecasting model.
    """

    model_path = Path(model_path)

    if not model_path.exists():
        raise FileNotFoundError(
            f"Forecasting model not found: {model_path}"
        )

    return joblib.load(model_path)


def generate_forecast(
    df,
    model_path=MODEL_PATH,
    steps=30
):
    """
    Generate future UAC care-load forecasts.

    Future dates are estimated using the median historical
    interval between available reporting dates.
    """

    if steps <= 0:
        raise ValueError("Forecast steps must be greater than zero.")

    if df.empty:
        raise ValueError("Input dataset is empty.")

    required_columns = [
        "date",
        "kpi_total_children_under_care"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data = data.dropna(subset=["date"])
    data = data.sort_values("date")

    if len(data) < 2:
        raise ValueError("At least two dated observations are required.")

    # Load fitted ARIMA model
    model = load_forecasting_model(model_path)

    # Generate forecast
    forecast_result = model.get_forecast(steps=steps)

    forecast_values = np.asarray(
        forecast_result.predicted_mean
    ).reshape(-1)

    confidence = np.asarray(
        forecast_result.conf_int()
    )

    if len(forecast_values) != steps:
        raise ValueError("Unexpected number of forecast values.")

    # Estimate future reporting dates
    median_gap = data["date"].diff().dropna().median()

    if pd.isna(median_gap) or median_gap <= pd.Timedelta(0):
        raise ValueError("Could not estimate reporting interval.")

    last_date = data["date"].iloc[-1]

    future_dates = [
        last_date + median_gap * (i + 1)
        for i in range(steps)
    ]

    forecast_df = pd.DataFrame({
        "forecast_date": future_dates,
        "forecasted_total_children_under_care": forecast_values,
        "lower_confidence_bound": confidence[:, 0],
        "upper_confidence_bound": confidence[:, 1]
    })

    return forecast_df


def save_forecast(forecast_df, output_path):
    """
    Save generated forecast to CSV.
    """

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    forecast_df.to_csv(output_path, index=False)

    return output_path
