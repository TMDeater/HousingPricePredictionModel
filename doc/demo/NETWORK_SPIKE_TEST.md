# Network-Spike Test - POST /predict

## Test Scenario

- Target: `http://127.0.0.1:8000/predict`
- Requests: 1,000
- Concurrent clients: 50
- Warm-up requests: 20
- Container: Docker Compose with 4 Uvicorn workers

## Final Result

| Metric | Result |
|---|---:|
| Successful requests | 1,000 |
| Failed requests | 0 |
| HTTP 200 responses | 1,000 |
| HTTP 5xx responses | 0 |
| Duration | 5.788 seconds |
| Throughput | 172.76 requests/second |
| Minimum latency | 11.31 ms |
| Median latency | 235.85 ms |
| Mean latency | 280.69 ms |
| p95 latency | 662.83 ms |
| p99 latency | 1007.23 ms |
| Maximum latency | 1,738.83 ms |

The p95 acceptance target of under 500 ms was not met. There were no request
failures or container crashes, and `/health` remained HTTP 200 after the spike.

## Worker Comparison

| Uvicorn Workers | p95 Latency | p99 Latency | Throughput |
|---:|---:|---:|---:|
| 1 | 670.54 ms | 992.36 ms | 207.41 req/s |
| 2 | 719.98 ms | 1,136.72 ms | 190.43 req/s |
| 4 (final baseline) | 662.83 ms | 1,007.23 ms | 172.76 req/s |

The 4-worker configuration produced the best measured p95 and p99 among the
completed runs. The synchronous prediction route uses FastAPI worker threads
to avoid blocking the async event loop.

## Remaining Optimization

- Optimize single-prediction preprocessing to reduce per-request overhead.
- Investigate Pydantic and pandas conversion cost under concurrency.
- Consider a thread-safe NumPy-based prediction path for single requests.
- Test a 100-concurrency scenario separately if higher burst capacity is needed.
- The 500 ms target should be treated as a release gate, not waived.
