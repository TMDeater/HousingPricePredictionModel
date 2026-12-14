from pathlib import Path
from typing import Iterable

import pandas as pd
from sklearn.model_selection import train_test_split


FEATURE_NAMES = [
    "square_footage",
    "bedrooms",
    "bathrooms",
    "year_built",
    "lot_size",
    "distance_to_city_center",
    "school_rating",
]
TARGET_NAME = "price"


def load_dataset(dataset_path: str | Path) -> pd.DataFrame:
    data = pd.read_csv(dataset_path)
    data.columns = data.columns.str.strip()
    data = data.drop(columns=["id"], errors="ignore")
    return data


def validate_dataset(data: pd.DataFrame) -> pd.DataFrame:
    required = set(FEATURE_NAMES + [TARGET_NAME])
    missing_columns = sorted(required - set(data.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    clean = data.loc[:, FEATURE_NAMES + [TARGET_NAME]].copy()
    if clean.isna().any().any():
        raise ValueError("Dataset contains missing values")
    if (clean[TARGET_NAME] <= 0).any():
        raise ValueError("Price values must be greater than zero")
    if (clean["square_footage"] <= 0).any():
        raise ValueError("Square footage values must be greater than zero")

    return clean


def split_dataset(
    data: pd.DataFrame,
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    clean = validate_dataset(data)
    features = clean[FEATURE_NAMES]
    target = clean[TARGET_NAME]
    return train_test_split(
        features,
        target,
        test_size=test_size,
        random_state=random_state,
    )


def validate_prediction_rows(rows: Iterable[dict]) -> pd.DataFrame:
    frame = pd.DataFrame(list(rows))
    missing_columns = sorted(set(FEATURE_NAMES) - set(frame.columns))
    if missing_columns:
        raise ValueError(f"Missing required features: {missing_columns}")

    extra_columns = sorted(set(frame.columns) - set(FEATURE_NAMES))
    if extra_columns:
        raise ValueError(f"Unexpected features: {extra_columns}")

    values = frame[FEATURE_NAMES].apply(pd.to_numeric, errors="coerce")
    if values.isna().any().any():
        raise ValueError("Prediction features must contain numeric values")
    if (values["square_footage"] <= 0).any():
        raise ValueError("Square footage values must be greater than zero")

    return values
