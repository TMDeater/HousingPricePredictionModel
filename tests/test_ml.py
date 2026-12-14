from pathlib import Path

import joblib

from src.ml.preprocess import FEATURE_NAMES, load_dataset, split_dataset


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "doc" / "House Price Dataset.csv"


def test_dataset_has_expected_shape_and_columns():
    data = load_dataset(DATASET_PATH)

    assert data.shape == (50, 8)
    assert "price" in data.columns
    assert all(feature in data.columns for feature in FEATURE_NAMES)


def test_train_test_split_has_no_missing_values():
    data = load_dataset(DATASET_PATH)
    X_train, X_test, y_train, y_test = split_dataset(data)

    assert len(X_train) == 40
    assert len(X_test) == 10
    assert not X_train.isna().any().any()
    assert not X_test.isna().any().any()


def test_trained_artifact_loads():
    artifact = joblib.load(PROJECT_ROOT / "models" / "house_price_model.pkl")

    assert artifact["model_type"] == "LinearRegression"
    assert artifact["feature_names"] == FEATURE_NAMES
    assert set(artifact["metrics"]) == {"r2", "mae", "rmse"}
    assert artifact["metrics"]["r2"] >= 0.5
