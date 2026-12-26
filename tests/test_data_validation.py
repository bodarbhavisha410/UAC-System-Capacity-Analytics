import pandas as pd
import pytest

from src.data_loader import load_interim_data
from src.data_cleaning import clean_uac_data
from src.validation import (
    validate_columns,
    validate_dates,
    validate_numeric_columns,
    generate_validation_report
)


def test_cleaning_removes_empty_rows():
    raw_data = pd.DataFrame({
        "Date": ["12/01/2023", None],
        "Apprehended": ["100", None],
        "CBP Custody": ["200", None],
        "Transferred": ["50", None],
        "HHS Care": ["2,484", None],
        "Discharged": ["40", None]
    })

    cleaned = clean_uac_data(raw_data)

    assert len(cleaned) == 1
    assert cleaned["children_in_hhs_care"].iloc[0] == 2484


def test_validate_columns():
    df = pd.DataFrame(columns=[
        "date",
        "children_apprehended",
        "children_in_cbp_custody",
        "children_transferred",
        "children_in_hhs_care",
        "children_discharged"
    ])

    assert validate_columns(df) is True


def test_missing_column_detection():
    df = pd.DataFrame({
        "date": ["2023-01-12"]
    })

    with pytest.raises(ValueError):
        validate_columns(df)


def test_duplicate_date_detection():
    df = pd.DataFrame({
        "date": pd.to_datetime([
            "2023-01-12",
            "2023-01-12"
        ])
    })

    result = validate_dates(df)

    assert result["duplicate_dates"] == 1


def test_validation_report():
    df = load_interim_data()

    report = generate_validation_report(df)

    assert report["total_rows"] > 0
    assert report["total_columns"] == 6