# Housing Price Prediction Model - Agent Workflows & Conventions

## Project Truth

### What This Project Is
A fullstack API application that predicts housing prices using machine learning. Built with FastAPI, Python 3.12+, scikit-learn, and containerized with Docker.

### Core Purpose
- Provide RESTful endpoints for price prediction (single and batch)
- Expose model coefficients and performance metrics
- Enable live demo during technical interviews

### Success Metrics
- **Accuracy**: Model should demonstrate reasonable R² score on training data
- **Performance**: API response time under 500ms for single predictions
- **Demo Readiness**: All endpoints working in Docker container
- **Documentation**: Complete README, role docs, and demo walkthroughs

---

## Commands & Conventions

### Development Workflow
```bash
# Project root
cd HousingPricePredictionModel

# Local development with docker-compose
docker-compose up --build

# Run tests
pytest

# Linting (optional - add if needed)
black src/
flake8 src/

# Docker build
docker build -t housing-price-predictor .
```

### Code Structure Convention
```
project-root/
├── src/
│   ├── app.py              # FastAPI application entry point
│   ├── models/             # Pydantic schemas
│   │   ├── request.py      # Request validation schemas
│   │   └── response.py     # Response model definitions
│   ├── ml/
│   │   ├── __init__.py
│   │   ├── train.py        # Model training script
│   │   ├── predict.py      # Prediction logic
│   │   └── evaluate.py     # Evaluation metrics
│   └── config.py           # Configuration constants
├── models/                 # Trained model artifacts
│   └── house_price_model.pkl
├── tests/
│   ├── test_api.py         # API endpoint tests
│   ├── test_ml.py          # ML logic tests
│   └── conftest.py         # Test fixtures
├── Dockerfile              # Production container
├── docker-compose.yml      # Local development setup
├── .dockerignore
├── README.md               # Project documentation
├── doc/
│   ├── PROJECT_SCOPE.md
│   ├── ROLES_AND_RESPONSIBILITIES.md
│   ├── PHASE_COLLABORATION.md
│   ├── demo/
│   ├── model/
│   ├── phases/
│   └── qa/
└── .agents/
    └── roles/
```

### Git Workflow
- **Branch naming**: `feature/<description>`, `bugfix/<issue>`, `docs/<topic>`
- **Commit messages**: Conventional commits format
- **Main branch**: Production-ready code only
- **PR reviews**: At least 2 approvals before merge

---

## Handoff Rules

### Between ML Engineer and Backend API
1. **Model artifacts**: Place `.pkl` or `.joblib` file in `models/` directory
2. **Documentation**: ML Engineer documents preprocessing steps, features used
3. **API integration**: Backend API receives serialized model, loads in app.py
4. **Timing**: Handoff occurs after Phase 1 code review

### Between Backend API and DevOps
1. **Source code**: Complete API implementation in `src/` directory
2. **Environment variables**: Document required env vars for `/health`, `/predict`, `/model-info`
3. **Docker integration points**: Port mappings (default 8000), health check endpoint
4. **README sections**: DevOps writes deployment, usage, requirements

### Between All Roles and QA/Demo
1. **Testing**: QA collaborates on all roles' code for integration tests
2. **Demo prep**: Share demo scenarios with each role
3. **Bug reports**: Use GitHub issues or shared document for tracking
4. **Performance**: Collect response times, model accuracy metrics

---

## Communication Channels

### Slack/Discord (if using team chat)
- `#general`: Announcements, project updates
- `#model-dev`: ML Engineer + Backend API discussions
- `#deployment`: DevOps + all roles for container issues
- `#demo-prep`: QA/Demo coordinating demo flow

### Code Reviews
- **PR template**: Include checklist, test coverage note, documentation check
- **Review time**: Aim to review within 24 hours of PR creation
- **Blocking**: Comment with specific ask, not just "LGTM"

### Documentation Standards
- **Markdown**: Use consistent heading levels (`#`, `##`, `###`)
- **Code blocks**: Always include language identifier (```python, ```bash)
- **Links**: Add relative paths or GitHub links for references
- **Commit messages**: Include component affected and change type

---

## Emergency Procedures

### Build Fails
1. Check Python version compatibility (`python --version`)
2. Verify model file location in Docker context
3. Review `.dockerignore` for accidentally excluded files
4. Escalate to DevOps + Project Lead

### API Endpoints Return Errors
1. Check `/health` endpoint first
2. Verify model loaded successfully (`model-info` returns data)
3. Test with sample payload from QA test cases
4. Escalate to Backend API, then Project Lead if unresolved

### Demo Day Last Minute Issues
1. **Model won't load**: Quick retrain with existing preprocessing code (ML Engineer)
2. **Container crash**: Quick rebuild, check logs for error messages (DevOps)
3. **API timeout**: Reduce model complexity or use cached predictions (Project Lead decides)
4. **Missing documentation**: QA/Demo creates quick-start guide on the fly

---

## Tooling Stack

### Required Tools
- Python 3.12+
- pip / poetry for dependency management
- pytest for testing
- black, isort for code formatting (optional)
- pre-commit hooks (if using CI)

### Optional but Recommended
- Docker Desktop
- GitHub Actions or similar CI/CD
- VS Code with Python extensions
- Swagger UI access (built into FastAPI)

---

## Version Control Strategy

### Semantic Versioning
- **Major**: Breaking API changes
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes only

### Tags
- `v1.0.0`: Initial release
- `v1.1.0`: Add model-info endpoint if not present
- `v1.2.0`: Performance improvements
- Each tag includes commit hash for reproducibility

---

## Security Considerations

### Data Privacy
- No PII in training data (confirm with ML Engineer)
- API doesn't store user data between requests

### Rate Limiting
- Implement if demo goes beyond 100 requests (Backend API + DevOps)

### Input Validation
- Validate all inputs via Pydantic schemas
- Reject malformed JSON with clear error messages

### Container Security
- Non-root user in Dockerfile (DevOps)
- Minimize attack surface, use Python slim base image
