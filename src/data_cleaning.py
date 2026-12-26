import pandas as pd


EXPECTED_COLUMNS = [
    "date",
    "children_apprehended",
    "children_in_cbp_custody",
    "children_transferred",
    "children_in_hhs_care",
    "children_discharged"
]


def clean_uac_data(df):
    """
    Clean the original UAC dataset.

    Expected source column order follows the six
    fields documented in the company project requirements.
    """

    df = df.copy()

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Verify number of source columns
    if len(df.columns) != len(EXPECTED_COLUMNS):
        raise ValueError(
            f"Expected {len(EXPECTED_COLUMNS)} columns, "
            f"but found {len(df.columns)}."
        )

    # Standardize column names using documented source order
    df.columns = EXPECTED_COLUMNS

    # Convert dates
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce",
        dayfirst=True
    )

    # Convert numeric columns
    numeric_columns = EXPECTED_COLUMNS[1:]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column]
            .astype(str)
            .str.replace(",", "", regex=False)
            .str.strip()
            .replace({"": None, "nan": None}),
            errors="coerce"
        )

    # Remove rows with invalid dates
    df = df.dropna(subset=["date"])

    # Sort chronologically
    df = (
        df.sort_values("date")
        .reset_index(drop=True)
    )

    return df


def save_cleaned_data(df, output_path):
    """
    Save cleaned dataset as CSV.
    """
    output_path = str(output_path)

    df.to_csv(output_path, index=False)

    return output_path