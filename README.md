# Housing Price Prediction API

A FastAPI and scikit-learn service that predicts housing prices from seven features.

## Requirements

- Python 3.12+
- Docker Desktop or Docker Engine with Compose

## Local Setup

```bash
python -m pip install -r requirements.txt
python -m src.ml.train
python -m pytest
python -m uvicorn src.app:app --host 0.0.0.0 --port 8000
```

Open:

- Swagger UI: `http://localhost:8000/docs`
- Health: `http://localhost:8000/health`
- Model info: `http://localhost:8000/model-info`

## Docker

```bash
docker compose up --build
docker compose ps
docker compose logs -f api
docker compose down
```

The container exposes port `8000` and runs as a non-root user. It includes the
trained model at `models/house_price_model.pkl`.

## Environment Variables

| Variable | Default | Purpose |
|---|---|---|
| `MODEL_PATH` | `/app/models/house_price_model.pkl` in Docker | Serialized model artifact |
| `API_HOST` | `0.0.0.0` | Uvicorn bind address |
| `API_PORT` | `8000` | Uvicorn port |
| `LOG_LEVEL` | `info` | Application log level |
| `API_WORKERS` | `1` locally / `4` in Compose | Uvicorn worker process count |

## API Example

### Single Prediction

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d "{\"square_footage\":1550,\"bedrooms\":3,\"bathrooms\":2,\"year_built\":1997,\"lot_size\":6800,\"distance_to_city_center\":4.1,\"school_rating\":7.6}"
```

### Batch Prediction

Send a JSON array of the same housing feature objects to `/predict`.

## Phase 3 Network-Spike Test

After starting the container, run 1,000 `/predict` requests with 50 concurrent
clients:

```bash
docker compose up --build -d
python tests/load_test_predict.py --requests 1000 --concurrency 50
docker compose ps
docker compose logs --tail=50 api
```

The test reports throughput, success/error counts, and minimum, median, p95,
p99, and maximum network latency. The Phase 3 acceptance target is p95 latency
below 500 ms with no `5xx` responses.

## Validation

The API validates required fields and numeric ranges. Invalid payloads return
HTTP `422`. If the model artifact cannot be loaded, `/predict` and
`/model-info` return HTTP `503`.

## Documentation

- [Project scope](doc/PROJECT_SCOPE.md)
- [Role responsibilities](doc/ROLES_AND_RESPONSIBILITIES.md)
- [Phase collaboration](doc/PHASE_COLLABORATION.md)
- [Demo walkthrough](doc/demo/DEMO_WALKTHROUGH.md)
- [Network-spike test](doc/demo/NETWORK_SPIKE_TEST.md)
- [QA test summary](doc/qa/QA_TEST_SUMMARY.md)
- [Model card](doc/model/MODEL_CARD.md)
- [Phase gates](doc/phases/)
