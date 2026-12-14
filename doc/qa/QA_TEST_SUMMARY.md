# QA Test Summary

## Automated Tests

The complete pytest suite currently contains 11 tests covering dataset shape,
train/test splitting, artifact loading, health, single and batch prediction,
model metadata, invalid inputs, missing features, empty batches, and latency.

Current result: **11 passed**.

## Container Verification

- Docker image build: Pass
- Docker Compose startup: Pass
- `/health`: Pass
- `/predict`: Pass
- `/model-info`: Pass
- Non-root container startup: Verified by Dockerfile configuration
- Multi-stage Docker build: Pass
- Compose health state: Pass
- Clean container restart: Pass
- Batch prediction: Pass
- Invalid input HTTP 422: Pass
- Container single prediction round-trip: Approximately 88.7 ms
- Test warning: FastAPI/Starlette TestClient reports an `httpx` deprecation warning

## Known Limitations

- The holdout R² is strong for the attached 50-row sample, but the dataset is
  small and is not evidence for real-world production accuracy.
- The test latency check measures the TestClient call rather than a network
  round trip.
- Docker health status may take a few seconds after container startup.
- At 50 concurrent clients and 1,000 `/predict` requests, p95 latency was
  662.83 ms and p99 latency was 1007.23 ms. All 1,000 requests returned HTTP
  200, with no `5xx` responses or post-test health failure.
