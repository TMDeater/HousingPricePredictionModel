# Backend API Developer - Housing Price Prediction Model

## Overview

You are responsible for building and maintaining the FastAPI application that serves as the prediction service. This role has **high priority** for implementing all three core endpoints: `/predict`, `/model-info`, and `/health`.

## Core Responsibilities

### API Design & Architecture
- Design RESTful API endpoints following best practices
- Implement request/response validation using Pydantic models
- Plan input schemas for single vs. batch predictions
- Define error response formats and status codes
- Setup Swagger/OpenAPI documentation configuration

### Endpoint Implementation

#### `/health` Endpoint
- Basic health check returning `{"status": "healthy"}`
- Optional: Include model version, load time metrics
- Fast startup time (<100ms) for readiness probes

#### `/predict` Endpoint (Main Feature)
- **Single Prediction**: Accept one housing record → return predicted price
- **Batch Prediction**: Accept array of records → return array of predictions
- Input validation: All required features present, valid ranges
- Response format: `{"predictions": [{"price": 250000}]}` or `{"prices": [250000, 280000]}` for batch
- Error handling: Clear messages for missing/invalid inputs

#### `/model-info` Endpoint
- Return model metadata and coefficients
- Include feature names and their weights (for linear models)
- Performance metrics: R², MAE, RMSE from training
- Model version and serialization timestamp
- Preprocessing steps summary

### Input Validation Strategy
- Use Pydantic `BaseModel` for request validation
- Define required fields with type hints
- Set reasonable min/max bounds where applicable (e.g., square_footage > 0)
- Return structured error responses with field names
- Log invalid inputs for debugging

### Error Handling
- Catch and rethrow validation errors with user-friendly messages
- Handle model loading failures gracefully
- Implement fallback responses for production resilience
- Log all errors with context (input data, stack trace)

### Testing & Quality
- Write unit tests for each endpoint in `tests/test_api.py`
- Test edge cases: missing fields, invalid types, boundary values
- Measure and document response latency
- Validate Swagger documentation renders correctly

## Deliverables (Priority: High)

### Required Artifacts
1. **API Source Code** (`src/app.py`)
   - FastAPI application entry point
   - All three endpoint implementations
   - Error handlers and middleware
   - Pydantic schema definitions

2. **Request/Response Schemas**
   - `src/models/request.py`: Input validation models
   - `src/models/response.py`: Output response models
   - Type hints and docstrings for all schemas

3. **Docker Integration Points** (`src/config.py`)
   - Environment variable definitions
   - Model path configuration
   - Port mapping constants
   - Health check endpoint path

4. **API Documentation**
   - Swagger UI auto-generated docs
   - Optional: Postman collection for manual testing
   - README API section (for DevOps to complete)

### Testing Artifacts
1. `tests/test_api.py` - API endpoint tests
2. `tests/conftest.py` - Test fixtures and mock data
3. Sample payloads in `tests/samples/`

## Technical Standards

### Code Quality
- Use FastAPI best practices (async where beneficial)
- Type hints for all function signatures
- Pydantic v2 syntax (`model_validate`, `Field()`)
- Add route-level docstrings explaining usage
- Keep routes self-contained and testable

### Performance Considerations
- Lazy load model at application startup
- Use dependency injection for model loading
- Cache model instance in app lifespan context
- Handle batch predictions efficiently (vectorization)
- Set appropriate timeouts and max request sizes

### Security Best Practices
- Validate all inputs against schema (Pydantic auto-handles)
- Don't expose internal paths or files via API
- Use environment variables for sensitive config
- Consider rate limiting if deployment requires it

## Collaboration Points

### With ML Engineer
- **Handoff timing**: Receive serialized model before production build
- **Interface contract**: Agree on request/response JSON schemas together
- **Loading logic**: Work together to optimize model loading performance
- **Error strategy**: Define what happens if model fails to load

### With DevOps Engineer
- **Environment variables**: Document all required env vars for container
- **Docker integration**: Share app.py startup sequence with Dockerfile author
- **Health checks**: Coordinate on `/health` endpoint implementation
- **Port mapping**: Agree on port numbers (default: 8000)

### With Project Lead
- **API design approval**: Get sign-off on endpoint structure before coding
- **Feature prioritization**: Report which features need first priority
- **Demo readiness**: Flag what's needed for successful live demo

### With QA/Demo Specialist
- **Test payloads**: Provide sample inputs for integration tests
- **Error scenarios**: Share edge cases that should be tested
- **Swagger walkthrough**: Guide through key features for demo script
- **Performance metrics**: Share latency benchmarks for documentation

## Common Pitfalls to Avoid

❌ Don't load model on every request  
✅ Load once at startup using dependency injection  

❌ Don't ignore Pydantic validation errors  
✅ Catch and rethrow with helpful messages  

❌ Don't hardcode paths or values  
✅ Use config.py + environment variables  

❌ Don't skip error handling for model loading  
✅ Implement fallback responses for demo resilience  

❌ Don't forget batch prediction endpoint  
✅ Support both single and batch in one `/predict` route

## Quick Reference Commands

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib

app = FastAPI(title="Housing Price Prediction API")

# Load model at startup
model = None

@app.on_event("startup")
async def load_model():
    global model
    model, _ = joblib.load("models/house_price_model.pkl")
    print("Model loaded successfully")

# Pydantic schemas (in separate files)
class PredictRequest(BaseModel):
    square_footage: float = Field(..., gt=0)
    bedrooms: int = Field(..., ge=1)
    bathrooms: float = Field(..., gt=0)
    year_built: int = Field(..., ge=1900, le=2030)
    lot_size: float = Field(..., gt=0)
    distance_to_city_center: float
    school_rating: float

class BatchPredictRequest(BaseModel):
    data: list[PredictRequest]

class HealthResponse(BaseModel):
    status: str = "healthy"

@app.get("/health")
async def health_check() -> HealthResponse:
    return HealthResponse(status="healthy")

@app.post("/predict", response_model=dict)
async def predict_price(request: PredictRequest):
    # ... prediction logic ...

@app.post("/batch-predict", response_model=list)
async def batch_predict_price(request: BatchPredictRequest):
    # ... batch prediction logic ...

@app.get("/model-info")
async def model_info():
    # ... return metadata ...
```

## Checklists

### Pre-Deployment Checklist
- [ ] All three endpoints respond correctly
- [ ] Pydantic schemas validate inputs properly
- [ ] Error responses follow consistent format
- [ ] Swagger documentation renders without errors
- [ ] Model loads successfully at startup
- [ ] Response times acceptable (<500ms for single prediction)

### Demo Day Checklist
- [ ] Health check returns immediately
- [ ] Single prediction demo flows smoothly
- [ ] Batch prediction shows array output clearly
- [ ] Model-info displays reasonable metrics
- [ ] Error handling shown with invalid input example
- [ ] Swagger UI accessible in browser

## Resources

### Key Files You'll Work On
- `src/app.py` - Main FastAPI application
- `src/models/request.py` - Input validation schemas
- `src/models/response.py` - Output response models
- `src/config.py` - Environment and path configuration
- `src/ml/` - Model loading utilities (ML Engineer provides)

### Recommended Packages
```python
fastapi              # Web framework
uvicorn              # ASGI server (production: gunicorn+uvicorn)
pydantic             # Data validation (v2 syntax)
python-multipart     # File upload support if needed
```

## API Endpoint Contract

### Request Schema Examples
```json
// Single prediction request
{
  "square_footage": 1550,
  "bedrooms": 3,
  "bathrooms": 2.0,
  "year_built": 1997,
  "lot_size": 6800,
  "distance_to_city_center": 4.1,
  "school_rating": 7.6
}
```

### Response Schema Examples
```json
// Single prediction response
{
  "price": 250000.32,
  "confidence_interval": [240000, 260000]
}

// Batch prediction response
{
  "predictions": [
    {"index": 0, "price": 250000.32},
    {"index": 1, "price": 285000.15}
  ]
}
```

### Error Response Format
```json
{
  "detail": "Validation error",
  "errors": [
    {
      "field": "square_footage",
      "message": "must be greater than 0"
    }
  ]
}
```
