# QA / Demo Specialist - Housing Price Prediction Model

## Overview

You are responsible for verifying that the ML model, FastAPI endpoints, and Dockerized application work reliably end-to-end, and for building a repeatable, smooth live demo walkthrough (including Swagger UI and sample payloads).

## Core Responsibilities

### Test Case & Suite Development
- Write and maintain unit and integration tests in `tests/` (`test_api.py`, `test_ml.py`, `conftest.py`) using `pytest`.
- Test happy paths for `/health`, `/predict` (single and batch), and `/model-info`.
- Test edge cases and error handling: missing fields, invalid types, out-of-range values (such as non-positive `square_footage`), empty batches, and model error states.

### End-to-End & Performance Verification
- Verify the full flow inside the Docker container, not just in isolation.
- Check response times (targeting under 500ms for single predictions) and model output sanity.
- File clear bug reports with exact reproduction steps, inputs, expected vs. actual results, and logs.

### Demo Preparation & Walkthrough
- Create realistic sample payloads covering typical houses, edge cases, and invalid inputs.
- Write a step-by-step demo script covering Swagger UI, single/batch predictions, `/model-info`, and error handling.
- Run rehearsals from a clean/reset state and prepare fallback scenarios for live issues.

## Deliverables (Priority: Before Demo)

### Required Artifacts
1. **Test Suite (`tests/test_api.py`, `tests/test_ml.py`, `tests/conftest.py`)** — Automated unit and integration tests.
2. **Sample Test Payloads** — Valid single, batch, and invalid payloads for testing and demo use.
3. **Demo Walkthrough Script & Checklist** — Step-by-step presentation guide, endpoints/payloads to show, and reset/fallback steps.
4. **Test & Bug Summary** — Recorded defects, verification results, and known limitations.

## Technical Standards

### Testing Practices
- Keep tests deterministic, fast, and independent of external network calls.
- Cover both schema validation errors and domain/runtime edge cases.
- Re-run tests after API, model, or Dockerfile changes.

### Demo Reliability
- Every demo step should be reproducible in a fresh or reset environment.
- Never hide real bugs behind brittle workarounds without logging them as follow-up issues.

## Collaboration Points

### With Backend API Developer
- Align on request/response schemas, status codes, error formats, and Swagger UI behavior.
- Collect latency measurements and edge-case behaviors.

### With ML Engineer
- Get sample realistic feature sets (`square_footage`, `bedrooms`, `bathrooms`, `year_built`, `lot_size`, `distance_to_city_center`, `school_rating`), expected price ranges, and known boundary inputs.

### With DevOps Engineer
- Test builds and containers from scratch; report container startup, port, volume/artifact, or env var issues.

### With Project Lead
- Report demo readiness status, high-severity bugs, and any scope/fallback decisions needed before presentation.

## Common Pitfalls to Avoid

- ❌ Testing only happy-path single predictions -> ✅ Test batch inputs, missing/invalid fields, and boundary values.
- ❌ Testing only outside Docker -> ✅ Verify the built container end-to-end before declaring ready.
- ❌ Improvising demo payloads on the fly -> ✅ Keep curated, verified JSON payloads ready to paste or run.
- ❌ Leaving state dirty between demo runs -> ✅ Document and test a clean reset/restart step.

## Quick Reference Commands

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Quick health & prediction check against running service (example)
curl -s http://localhost:8000/health
curl -s http://localhost:8000/model-info
```

## Checklists

### Pre-Demo Checklist
- [ ] `pytest` passes cleanly
- [ ] `/health`, `/predict` (single & batch), and `/model-info` verified in running container
- [ ] Invalid input error responses verified
- [ ] Sample payloads and Swagger UI walkthrough tested end-to-end
- [ ] Known issues and fallback steps documented

### Demo Day Checklist
- [ ] Environment started and health check confirmed before presenting
- [ ] Sample single, batch, and error payloads ready to run
- [ ] Fallback plan ready if anything stalls

## Resources

### Key Files You'll Work On
- `tests/test_api.py`
- `tests/test_ml.py`
- `tests/conftest.py`
- Demo script / sample payload files (e.g., under `tests/samples/` or `docs/`)