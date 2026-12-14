from pathlib import Path
from datetime import datetime, timezone

import joblib
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.ml.evaluate import calculate_metrics
from src.ml.preprocess import FEATURE_NAMES, load_dataset, split_dataset


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_PATH = PROJECT_ROOT / "doc" / "House Price Dataset.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "house_price_model.pkl"


def train(
    dataset_path: str | Path = DATASET_PATH,
    model_path: str | Path = MODEL_PATH,
) -> dict:
    data = load_dataset(dataset_path)
    X_train, X_test, y_train, y_test = split_dataset(data)

    pipeline = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("model", LinearRegression()),
        ]
    )
    pipeline.fit(X_train, y_train)

    metrics = calculate_metrics(pipeline, X_test, y_test)
    coefficients = pipeline.named_steps["model"].coef_.tolist()
    artifact = {
        "model": pipeline,
        "model_type": "LinearRegression",
        "feature_names": FEATURE_NAMES,
        "metrics": metrics,
        "coefficients": {
            name: float(coefficient)
            for name, coefficient in zip(FEATURE_NAMES, coefficients)
        },
        "trained_at": datetime.now(timezone.utc).isoformat(),
        "dataset": str(Path(dataset_path).name),
    }

    destination = Path(model_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, destination)
    return artifact


if __name__ == "__main__":
    trained = train()
    print(trained["metrics"])
