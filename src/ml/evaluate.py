from typing import Any

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np


def calculate_metrics(model: Any, features: Any, actual: Any) -> dict[str, float]:
    predictions = model.predict(features)
    return {
        "r2": float(r2_score(actual, predictions)),
        "mae": float(mean_absolute_error(actual, predictions)),
        "rmse": float(np.sqrt(mean_squared_error(actual, predictions))),
    }
