# Role Definitions - Housing Price Prediction Model

## Project Lead

### Responsibilities
- **Scope & Architecture Decisions**
  - Define project scope and technology stack
  - Make architectural decisions (e.g., RESTful API design)
  - Ensure alignment with business goals and interview requirements
  
- **Demo Readiness**
  - Coordinate demo preparation across all roles
  - Validate that all deliverables meet success criteria
  - Prepare presentation materials

- **Communication & Coordination**
  - Facilitate communication between team members
  - Prioritize tasks and manage timeline
  - Handle escalations and scope changes

### Deliverables (Always)
- Updated project scope documents
- Architecture decision records
- Demo readiness checklist
- Risk assessment log

---

## ML Engineer

### Responsibilities
- **Data Exploration & Analysis**
  - Load and inspect dataset (`House Price Dataset.csv`)
  - Perform exploratory data analysis (EDA)
  - Identify correlations and feature importance
  
- **Feature Engineering**
  - Data cleaning and preprocessing
  - Handle missing values, outliers
  - Feature scaling/normalization if needed
  
- **Model Development**
  - Select appropriate regression algorithm
  - Train model on training dataset
  - Hyperparameter tuning (optional)
  
- **Model Evaluation**
  - Calculate metrics: R², MAE, RMSE
  - Generate confusion matrix/confusion plots
  - Document model performance
  
- **Serialization**
  - Save trained model using pickle/joblib
  - Create versioned model artifacts

### Deliverables (Priority: Highest)
1. Data analysis report
2. Feature preprocessing pipeline
3. Trained and serialized model
4. Model evaluation metrics document
5. Training scripts and notebooks

---

## Backend API Developer

### Responsibilities
- **API Design & Implementation**
  - Design RESTful API endpoints
  - Implement request/response schemas (Pydantic)
  - Input validation and error handling
  
- **Endpoint Development**
  - `/predict` - Accept features, return predictions (single/batch)
  - `/model-info` - Return model coefficients and metrics
  - `/health` - Health check endpoint
  
- **FastAPI Configuration**
  - Setup FastAPI application structure
  - Configure Swagger/OpenAPI documentation
  - Implement middleware (logging, monitoring)

### Deliverables (Priority: High)
1. API source code in GitHub repository
2. Request/response schema definitions
3. Docker integration points
4. Error handling strategies
5. API documentation

---

## DevOps Engineer

### Responsibilities
- **Containerization**
  - Create optimized Dockerfile for Python app
  - Implement multi-stage builds if needed
  - Set up `.dockerignore` files
  
- **Docker Compose**
  - Create `docker-compose.yml` for local development
  - Include all services (app, optional database)
  
- **Documentation**
  - Write comprehensive README.md
  - Setup deployment instructions
  - Document environment variables

- **CI/CD Pipeline** (if time permits)
  - GitHub Actions or similar CI setup
  - Automated testing on push
  - Container build and push automation

### Deliverables (Priority: Medium)
1. Production-ready Dockerfile
2. Docker Compose configuration
3. Complete README.md
4. Deployment guide
5. Environment variable documentation

---

## QA / Demo Specialist

### Responsibilities
- **Test Case Development**
  - Write unit tests for API endpoints
  - Create integration test suite
  - Develop end-to-end demo scenarios
  
- **Swagger Walkthrough Script**
  - Prepare demo flow for presentation
  - Identify key features to showcase
  - Document known limitations

- **Demo Preparation**
  - Verify all endpoints work live
  - Prepare sample payloads for testing
  - Create demo environment (local or staging)

- **Documentation**
  - Write test report
  - Document demo script and checklist
  - Record video if required

### Deliverables (Priority: Before Demo)
1. Test suite codebase
2. Swagger walkthrough documentation
3. Demo readiness checklist
4. Bug report (if any issues found)
5. Performance testing results

---

## Role Collaboration Matrix

| Phase | Project Lead | ML Engineer | Backend API | DevOps | QA/Demo |
|-------|-------------|--------------|--------------|---------|----------|
| **Phase 1: Model & API** | Review, approve tech stack | Data prep, model training | Endpoint implementation | Docker setup prep | Write test cases |
| **Phase 2: Containerization** | Approve container strategy | Provide model artifacts | Integrate with Docker | Build production Dockerfile | Integration testing |
| **Phase 3: Deployment** | Final approval, demo planning | - | API documentation | README, deployment guide | Demo prep, walkthrough script |

---

## Communication Protocols

### Decision Making
- **Technical decisions**: Project Lead approves after technical consultation
- **Model architecture**: ML Engineer proposes, team reviews
- **API design**: Backend API proposes, team validates

### Escalation Path
1. Role-specific blocker → Raise to Project Lead
2. Architectural disagreement → Technical discussion → Project Lead decides
3. Demo readiness concerns → QA/Demo leads, Project Lead coordinates fixes

### Handoff Points
- ML Engineer → Backend API: Model artifacts via shared storage/GitHub
- Backend API → DevOps: API source code + Docker integration points
- DevOps → QA/Demo: Production-ready container + README
- All roles → QA/Demo: Integration testing collaboration before demo
