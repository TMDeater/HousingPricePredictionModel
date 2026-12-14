from contextlib import asynccontextmanager
import logging
from typing import Any

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

from src.config import LOG_LEVEL, MODEL_PATH
from src.ml.predict import predict_prices
from src.ml.preprocess import validate_prediction_rows
from src.models.request import HousingFeatures
from src.models.response import (
    BatchPredictionResponse,
    HealthResponse,
    ModelInfoResponse,
    Prediction,
    SinglePredictionResponse,
)


app_state: dict[str, Any] = {"artifact": None}
logger = logging.getLogger("housing_price_api")
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app_state["artifact"] = joblib.load(MODEL_PATH)
        logger.info("Model loaded successfully from %s", MODEL_PATH)
    except Exception as exc:
        app_state["artifact"] = None
        app.extra["model_load_error"] = str(exc)
        logger.exception("Model failed to load from %s", MODEL_PATH)
    yield
    app_state["artifact"] = None


app = FastAPI(
    title="Housing Price Prediction API",
    summary="Single and batch housing-price prediction",
    description=(
        "Predict housing prices with a serialized scikit-learn linear "
        "regression model. Use `/health` for service readiness and "
        "`/model-info` for model metrics and coefficients."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


def require_model() -> dict[str, Any]:
    artifact = app_state["artifact"]
    if artifact is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return artifact


@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Check API readiness",
    description="Returns 200 when the API and model are ready; 503 when the model is not loaded.",
)
async def health() -> HealthResponse:
    if app_state["artifact"] is None:
        raise HTTPException(
            status_code=503,
            detail=HealthResponse(status="degraded", model_loaded=False).model_dump(),
        )
    return HealthResponse(
        status="healthy",
        model_loaded=app_state["artifact"] is not None,
    )


@app.post(
    "/predict",
    response_model=SinglePredictionResponse | BatchPredictionResponse,
    summary="Predict one or more house prices",
    description="Accept a single housing feature object or an array of housing feature objects.",
)
def predict(payload: HousingFeatures | list[HousingFeatures]):
    artifact = require_model()
    rows = payload if isinstance(payload, list) else [payload]
    if not rows:
        raise HTTPException(status_code=422, detail="Batch prediction requires at least one row")

    try:
        frame = validate_prediction_rows([row.model_dump() for row in rows])
        prices = predict_prices(artifact, frame.to_dict(orient="records"))
    except (ValidationError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    if isinstance(payload, list):
        return BatchPredictionResponse(
            predictions=[Prediction(price=price) for price in prices]
        )
    return SinglePredictionResponse(price=prices[0])


@app.get(
    "/model-info",
    response_model=ModelInfoResponse,
    summary="Inspect model metadata",
    description="Returns model type, feature names, coefficients, training metrics, and artifact metadata.",
)
async def model_info() -> ModelInfoResponse:
    artifact = require_model()
    return ModelInfoResponse(
        model_type=artifact["model_type"],
        feature_names=artifact["feature_names"],
        coefficients=artifact["coefficients"],
        metrics=artifact["metrics"],
        trained_at=artifact["trained_at"],
        dataset=artifact["dataset"],
    )
