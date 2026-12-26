
import numpy as np
import pandas as pd


def calculate_metrics(actual, predicted):
    """
    Calculate forecasting evaluation metrics:
    MAE, RMSE, MAPE and sMAPE.
    """

    actual = np.asarray(actual, dtype=float)
    predicted = np.asarray(predicted, dtype=float)

    if len(actual) != len(predicted):
        raise ValueError(
            "Actual and predicted values must have equal length."
        )

    if len(actual) == 0:
        raise ValueError("Input arrays cannot be empty.")

    valid_mask = (
        np.isfinite(actual) &
        np.isfinite(predicted)
    )

    actual = actual[valid_mask]
    predicted = predicted[valid_mask]

    if len(actual) == 0:
        raise ValueError("No valid observations available.")

    errors = actual - predicted

    mae = np.mean(np.abs(errors))
    rmse = np.sqrt(np.mean(errors ** 2))

    # MAPE: ignore zero actual values
    nonzero_mask = actual != 0

    if nonzero_mask.any():
        mape = np.mean(
            np.abs(
                errors[nonzero_mask] / actual[nonzero_mask]
            )
        ) * 100
    else:
        mape = np.nan

    # sMAPE: avoid division by zero
    denominator = np.abs(actual) + np.abs(predicted)

    smape_values = np.divide(
        2 * np.abs(errors),
        denominator,
        out=np.zeros_like(denominator),
        where=denominator != 0
    )

    smape = np.mean(smape_values) * 100

    return {
        "MAE": round(float(mae), 4),
        "RMSE": round(float(rmse), 4),
        "MAPE": (
            round(float(mape), 4)
            if np.isfinite(mape) else None
        ),
        "sMAPE": round(float(smape), 4)
    }


def compare_forecasts(actual, predictions):
    """
    Compare multiple forecasting models.

    predictions format:
    {
        "Naive": predicted_values,
        "ARIMA": predicted_values
    }
    """

    if not predictions:
        raise ValueError("No model predictions provided.")

    results = []

    for model_name, predicted in predictions.items():

        metrics = calculate_metrics(
            actual,
            predicted
        )

        results.append({
            "Model": model_name,
            **metrics
        })

    return (
        pd.DataFrame(results)
        .sort_values("RMSE")
        .reset_index(drop=True)
    )


def calculate_confidence_interval_coverage(
    actual,
    lower_bound,
    upper_bound
):
    """
    Calculate the percentage of actual values
    falling inside the forecast confidence interval.
    """

    actual = np.asarray(actual, dtype=float)
    lower_bound = np.asarray(lower_bound, dtype=float)
    upper_bound = np.asarray(upper_bound, dtype=float)

    if not (
        len(actual) == len(lower_bound) == len(upper_bound)
    ):
        raise ValueError(
            "All input arrays must have equal length."
        )

    valid_mask = (
        np.isfinite(actual) &
        np.isfinite(lower_bound) &
        np.isfinite(upper_bound)
    )

    actual = actual[valid_mask]
    lower_bound = lower_bound[valid_mask]
    upper_bound = upper_bound[valid_mask]

    if len(actual) == 0:
        raise ValueError("No valid observations available.")

    if np.any(lower_bound > upper_bound):
        raise ValueError(
            "Lower confidence bound cannot exceed upper bound."
        )

    coverage = (
        (actual >= lower_bound) &
        (actual <= upper_bound)
    ).mean() * 100

    return round(float(coverage), 2)
