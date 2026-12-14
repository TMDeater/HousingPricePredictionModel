# Housing Price Prediction Model - Project Scope

## Overview

This is a fullstack Full Stack API project for predicting housing prices using machine learning. The system provides RESTful endpoints for price prediction, model information, and health monitoring.

## Technology Stack

### Backend
- **Language**: Python 3.12+
- **Framework**: FastAPI
- **ML Library**: Scikit-learn
- **Database**: Optional (SQLite/PostgreSQL for persistence)

### Infrastructure
- **Containerization**: Docker
- **API Documentation**: Swagger/OpenAPI
- **Deployment**: Container-based deployment

## Project Goals

1. Build a regression model trained on housing dataset features
2. Create RESTful API endpoints for prediction and metadata
3. Containerize the application with Docker
4. Deploy and expose via Swagger UI
5. Enable live demonstration during interviews

## Dataset Features

The model will predict `price` based on:
- square_footage
- bedrooms
- bathrooms
- year_built
- lot_size
- distance_to_city_center
- school_rating

## Core API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/predict` | POST | Accepts housing features and returns price predictions (single/batch) |
| `/model-info` | GET | Returns model coefficients and performance metrics |
| `/health` | GET | Simple health check endpoint |

## Project Phases

### Phase 1: Model Development & API Implementation
- Data preprocessing and feature engineering
- Model training with scikit-learn
- API endpoint implementation
- Unit testing

### Phase 2: Containerization
- Dockerfile creation
- Multi-stage builds for optimization
- Docker Compose for local development

### Phase 3: Deployment & Documentation
- Deploy to container registry
- Setup CI/CD pipeline
- Create README and documentation
- Swagger UI configuration

## Success Criteria

- [ ] All API endpoints functional
- [ ] Model achieves acceptable accuracy metrics
- [ ] Docker containers build successfully
- [ ] Swagger documentation displays correctly
- [ ] System can run live demo during interview
- [ ] Code is well-documented and maintainable
