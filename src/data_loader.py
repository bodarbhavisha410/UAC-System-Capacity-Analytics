from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "project-5.csv"

INTERIM_DATA_PATH = (
    PROJECT_ROOT / "data" / "interim" / "uac_eda_data.csv"
)

PROCESSED_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" /
    "uac_feature_engineered.csv"
)


def load_raw_data(path=RAW_DATA_PATH):
    """
    Load original company-provided CSV dataset.
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Raw dataset not found: {path}"
        )

    return pd.read_csv(path)


def load_interim_data(path=INTERIM_DATA_PATH):
    """
    Load cleaned interim dataset.
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Interim dataset not found: {path}"
        )

    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])

    return df


def load_processed_data(path=PROCESSED_DATA_PATH):
    """
    Load feature-engineered dataset.
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {path}"
        )

    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])

    return df