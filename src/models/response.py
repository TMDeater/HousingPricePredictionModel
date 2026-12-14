from pydantic import BaseModel


class Prediction(BaseModel):
    price: float


class SinglePredictionResponse(BaseModel):
    price: float


class BatchPredictionResponse(BaseModel):
    predictions: list[Prediction]


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool


class ModelInfoResponse(BaseModel):
    model_type: str
    feature_names: list[str]
    coefficients: dict[str, float]
    metrics: dict[str, float]
    trained_at: str
    dataset: str
