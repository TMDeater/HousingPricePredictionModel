from typing import Any

import pandas as pd

from src.ml.preprocess import FEATURE_NAMES


def predict_prices(artifact: dict[str, Any], rows: list[dict]) -> list[float]:
    frame = pd.DataFrame(rows)
    frame = frame[FEATURE_NAMES]
    return [float(value) for value in artifact["model"].predict(frame)]
