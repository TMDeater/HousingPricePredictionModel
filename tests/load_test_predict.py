import argparse
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor

import httpx


DEFAULT_PAYLOAD = {
    "square_footage": 1550,
    "bedrooms": 3,
    "bathrooms": 2,
    "year_built": 1997,
    "lot_size": 6800,
    "distance_to_city_center": 4.1,
    "school_rating": 7.6,
}


def percentile(values: list[float], percentage: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = max(0, round((percentage / 100) * (len(ordered) - 1)))
    return ordered[index]


def run_request(client: httpx.Client) -> tuple[float, int]:
    started = time.perf_counter()
    response = client.post("/predict", json=DEFAULT_PAYLOAD)
    elapsed_ms = (time.perf_counter() - started) * 1000
    return elapsed_ms, response.status_code


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run a network-spike load test against POST /predict."
    )
    parser.add_argument("--url", default="http://127.0.0.1:8000")
    parser.add_argument("--requests", type=int, default=1000)
    parser.add_argument("--concurrency", type=int, default=50)
    parser.add_argument("--warmup", type=int, default=20)
    args = parser.parse_args()

    if args.requests < 1 or args.concurrency < 1:
        parser.error("requests and concurrency must be greater than zero")

    with httpx.Client(base_url=args.url, timeout=10.0) as client:
        health = client.get("/health")
        if health.status_code != 200:
            raise SystemExit(
                f"Load test aborted: /health returned {health.status_code}"
            )

        with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
            list(executor.map(lambda _: run_request(client), range(args.warmup)))

        started = time.perf_counter()
        with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
            results = list(
                executor.map(lambda _: run_request(client), range(args.requests))
            )
        elapsed_seconds = time.perf_counter() - started

    latencies = [latency for latency, _ in results]
    statuses = [status for _, status in results]
    successful = sum(status == 200 for status in statuses)
    failures = len(statuses) - successful
    status_counts = {
        str(status): statuses.count(status)
        for status in sorted(set(statuses))
    }

    report = {
        "target": args.url,
        "requests": args.requests,
        "concurrency": args.concurrency,
        "warmup_requests": args.warmup,
        "successful_requests": successful,
        "failed_requests": failures,
        "status_counts": status_counts,
        "duration_seconds": round(elapsed_seconds, 3),
        "throughput_requests_per_second": round(
            args.requests / elapsed_seconds, 2
        ),
        "latency_ms": {
            "min": round(min(latencies), 2),
            "mean": round(statistics.fmean(latencies), 2),
            "median": round(statistics.median(latencies), 2),
            "p95": round(percentile(latencies, 95), 2),
            "p99": round(percentile(latencies, 99), 2),
            "max": round(max(latencies), 2),
        },
        "p95_acceptance_ms": 500,
        "p95_pass": percentile(latencies, 95) < 500,
    }

    print(json.dumps(report, indent=2))
    return 0 if failures == 0 and report["p95_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
