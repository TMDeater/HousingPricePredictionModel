# DevOps Engineer - Housing Price Prediction Model

## Overview

You are responsible for containerizing the FastAPI housing price prediction service, configuring local and production runtime environments, setting up CI/CD automation, and writing deployment and operational documentation. This role has **medium priority** overall and is critical in Phase 2 and Phase 3 so the app runs reliably in Docker and during live demos.

## Core Responsibilities

### Containerization
- Create a clean, reproducible `Dockerfile` for the Python 3.12+ FastAPI application.
- Use a slim base image and multi-stage builds where helpful to keep image size small and minimize attack surface[cite: 1, 3].
- Configure `.dockerignore` to exclude virtual environments, caches, temporary files, secrets, and unwanted artifacts.
- Run the container as a non-root user and expose port `8000` (or configured port).

### Docker Compose & Local Setup
- Maintain `docker-compose.yml` for local development and demo execution.
- Include optional services (such as a database) only when needed and clearly documented[cite: 3, 4].
- Ensure `models/house_price_model.pkl` is properly mounted or baked into the build as agreed with ML Engineer and Backend API[cite: 1, 5, 6].

### Health Checks & Observability
- Align container health checks with the Backend API `/health` endpoint[cite: 1, 5].
- Ensure container logs clearly show startup status, model loading, and runtime errors[cite: 1, 5].

### Documentation & CI/CD
- Write and maintain deployment, setup, and environment variable sections in `README.md`.
- Set up CI/CD workflows (such as GitHub Actions) to run linting and `pytest` and verify Docker builds.

## Deliverables (Priority: Medium)

### Required Artifacts
1. **`Dockerfile`** — Production-ready container build definition[cite: 1, 4].
2. **`docker-compose.yml`** — Local development and demo orchestration file[cite: 1, 4].
3. **`.dockerignore`** — Excludes unnecessary files and keeps build context lean[cite: 1, 4].
4. **Deployment & Setup Docs (`README.md`)** — Build, run, environment variable, and troubleshooting instructions.

### Optional / CI Artifacts
1. **CI/CD Workflow** (e.g., `.github/workflows/ci.yml`) — Automated tests and Docker build check[cite: 1, 4].

## Technical Standards

### Container & Runtime Practices
- Pin or specify compatible Python 3.12+ and dependency versions[cite: 1, 3].
- Never hardcode secrets, API keys, or `.env` files in the repository or image[cite: 1, 4].
- Pass configuration via environment variables (`HOST`, `PORT`, `MODEL_PATH`, `LOG_LEVEL`, etc.)[cite: 1, 5].
- Keep startup fast and predictable so `/health` and `/predict` are ready quickly[cite: 2, 5].

### Security & Hygiene
- Use a non-root user in the final container stage.
- Avoid copying raw datasets or training scratch files into production images unless required[cite: 1, 6].

## Collaboration Points

### With Backend API Developer
- **Handoff timing**: Receive API source code, port defaults (`8000`), and required environment variables[cite: 1, 5].
- **Health & startup**: Confirm `/health` behavior and startup timing inside the container[cite: 2, 5].

### With ML Engineer
- **Artifacts & size**: Coordinate on model artifact paths (`models/house_price_model.pkl`), size, and any OS/system dependencies[cite: 1, 6].

### With QA/Demo Specialist
- **Container testing & demo env**: Provide working container build/run commands and help diagnose container-level failures during testing and demo prep.

### With Project Lead
- **Strategy & escalations**: Get approval on deployment/CI scope and escalate build or environment blockers[cite: 2, 4].

## Common Pitfalls to Avoid

- ❌ Baking `.env` files or secrets into Docker images -> ✅ Pass runtime config via environment variables or compose env settings[cite: 1, 4].
- ❌ Bloated images from unconfigured `.dockerignore` -> ✅ Ignore `__pycache__`, `.git`, virtual envs, and large unused files[cite: 1, 4].
- ❌ Running production containers as `root` -> ✅ Switch to a non-root user before `CMD`[cite: 1].
- ❌ Leaving README out of sync with actual commands -> ✅ Test every documented command from a clean state.

## Quick Reference Commands

```bash
# Build image
docker build -t housing-price-predictor .

# Run with docker-compose
docker-compose up --build

# Check running containers and logs
docker ps
docker logs <container_name>

# Run test suite locally
pytest
```

## Checklists

### Phase 2 / Pre-Deployment Checklist
- [ ] docker build succeeds cleanly without warnings or missing files
- [ ] docker-compose up --build starts the service cleanly[cite: 1, 4]
- [ ] /health, /predict, and /model-info work against the containerized app
- [ ] Environment variables and setup steps are documented in README.md
- [ ] No secrets or unwanted artifacts are included[cite: 1, 4]

### Demo Day Checklist
- [ ] Fresh container startup verified ahead of demo[cite: 2, 4]
- [ ] Quick rebuild/restart command ready in case of container issue
- [ ] Logs easily accessible during live walkthrough

## Resources

### Key Files You'll Work On
- `Dockerfile`
- `docker-compose.yml`
- `.dockerignore`
- `README.md`
- `AGENTS.md`

### Recommended Tools
- Docker & Docker Compose
- GitHub Actions (optional CI)
- `pytest`, `black`, `flake8` / `ruff`