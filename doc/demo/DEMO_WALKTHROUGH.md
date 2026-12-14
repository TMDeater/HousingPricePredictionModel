# Demo Walkthrough

## Pre-Demo Setup

```bash
docker compose up --build -d
docker compose ps
python -m pytest
python tests/load_test_predict.py --requests 1000 --concurrency 50
```

Open `http://localhost:8000/docs`.

## Script

1. Use `/health` to confirm that the service and model are ready.
2. Open `/model-info` and explain the R², MAE, RMSE, feature coefficients, and model type.
3. Submit the following single prediction in Swagger:

```json
{
  "square_footage": 1550,
  "bedrooms": 3,
  "bathrooms": 2,
  "year_built": 1997,
  "lot_size": 6800,
  "distance_to_city_center": 4.1,
  "school_rating": 7.6
}
```

4. Submit a JSON array with two valid housing objects for batch prediction.
5. Submit `square_footage: 0` to demonstrate validation and HTTP `422`.
6. Stop with Docker Compose if needed:

```bash
docker compose down
```

## Fallback

If the container fails, restart from a clean state:

```bash
docker compose down
docker compose up --build
```

If Docker is unavailable, run the local server and repeat the Swagger checks:

```bash
python -m uvicorn src.app:app --host 127.0.0.1 --port 8000
```
