import pandas as pd


REQUIRED_COLUMNS = [
    "date",
    "children_apprehended",
    "children_in_cbp_custody",
    "children_transferred",
    "children_in_hhs_care",
    "children_discharged"
]


def validate_columns(df):
    """
    Check whether all required columns exist.
    """
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return True


def validate_dates(df):
    """
    Check date validity and duplicate dates.
    """
    if "date" not in df.columns:
        raise ValueError("Date column is missing.")

    dates = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    invalid_dates = dates.isna().sum()
    duplicate_dates = dates.duplicated().sum()

    return {
        "invalid_dates": int(invalid_dates),
        "duplicate_dates": int(duplicate_dates),
        "date_sorted": bool(dates.is_monotonic_increasing)
    }


def validate_numeric_columns(df):
    """
    Check missing and negative values in numeric columns.
    """
    numeric_columns = [
        col for col in REQUIRED_COLUMNS
        if col != "date"
    ]

    results = {}

    for column in numeric_columns:

        if column not in df.columns:
            continue

        values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        results[column] = {
            "missing_values": int(values.isna().sum()),
            "negative_values": int((values < 0).sum())
        }

    return results


def generate_validation_report(df):
    """
    Generate a complete data validation report.
    """
    validate_columns(df)

    report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "date_validation": validate_dates(df),
        "numeric_validation": validate_numeric_columns(df)
    }

    return report