import time


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model_loaded"] is True


def test_single_prediction(client, valid_house):
    response = client.post("/predict", json=valid_house)
    assert response.status_code == 200
    assert response.json()["price"] > 0


def test_batch_prediction(client, valid_house):
    response = client.post("/predict", json=[valid_house, valid_house])
    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 2


def test_model_info(client):
    response = client.get("/model-info")
    assert response.status_code == 200
    body = response.json()
    assert body["model_type"] == "LinearRegression"
    assert set(body["metrics"]) == {"r2", "mae", "rmse"}


def test_invalid_prediction(client, valid_house):
    invalid = dict(valid_house)
    invalid["square_footage"] = 0
    response = client.post("/predict", json=invalid)
    assert response.status_code == 422


def test_missing_feature(client, valid_house):
    invalid = dict(valid_house)
    invalid.pop("school_rating")
    response = client.post("/predict", json=invalid)
    assert response.status_code == 422


def test_empty_batch(client):
    response = client.post("/predict", json=[])
    assert response.status_code == 422


def test_single_prediction_latency(client, valid_house):
    started = time.perf_counter()
    response = client.post("/predict", json=valid_house)
    elapsed_ms = (time.perf_counter() - started) * 1000
    assert response.status_code == 200
    assert elapsed_ms < 500
