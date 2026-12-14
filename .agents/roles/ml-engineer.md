# ML Engineer - Housing Price Prediction Model

## Overview

You are responsible for developing and training the machine learning model that predicts housing prices based on various features (square footage, bedrooms, bathrooms, etc.). This role has **highest priority** for model-related deliverables.

## Core Responsibilities

### Data Exploration & Analysis
- Load and inspect `House Price Dataset.csv` from `doc/` directory
- Perform exploratory data analysis (EDA) using pandas/matplotlib/seaborn
- Identify feature correlations with price target variable
- Document findings in data analysis report
- Create visualizations for presentation during interview

### Feature Engineering & Preprocessing
- Clean and preprocess raw housing data
- Handle missing values (drop, impute, or create flags)
- Detect and address outliers
- Engineer derived features if beneficial (e.g., age of house = current_year - year_built)
- Scale/normalize numerical features for model training
- Split data into train/test sets with stratification

### Model Development
- Select appropriate regression algorithm (Linear Regression, Ridge, Lasso, Random Forest, XGBoost)
- Implement cross-validation strategy
- Train model on training dataset
- Tune hyperparameters using grid search or random search (optional)
- Document model selection rationale and hyperparameter choices

### Model Evaluation
- Calculate key metrics: R² score, MAE, RMSE, MSE
- Generate prediction error plots (actual vs predicted)
- Analyze feature importance rankings
- Document model performance with confidence intervals
- Decide if retraining needed based on results

### Serialization & Deployment Prep
- Save trained model using `pickle` or `joblib` to `models/` directory
- Create preprocessing pipeline object (scikit-learn Pipeline)
- Version model artifacts appropriately
- Document model loading requirements

## Deliverables (Priority: Highest)

### Required Artifacts
1. **Data Analysis Report** (`doc/data_analysis.md`)
   - Dataset overview and statistics
   - EDA visualizations and insights
   - Feature correlation analysis
   - Missing value strategy

2. **Preprocessing Pipeline** (`src/ml/preprocess.py`)
   - Feature cleaning functions
   - Data transformation logic
   - Train/test split implementation
   - Exportable pipeline object

3. **Trained Model Artifact** (`models/house_price_model.pkl`)
   - Serialized model + preprocessing steps
   - Ready to be loaded by FastAPI application

4. **Model Evaluation Report** (`doc/model_evaluation.md`)
   - Performance metrics (R², MAE, RMSE)
   - Feature importance rankings
   - Prediction error analysis
   - Model limitations and assumptions

5. **Training Scripts** (`src/ml/train.py`)
   - Complete model training code
   - Cross-validation implementation
   - Hyperparameter tuning logic
   - Evaluation metrics calculation

### Documentation Files
1. `doc/data_analysis.md` - EDA findings and visualizations
2. `doc/model/MODEL_CARD.md` - Model metadata and documentation
3. `src/ml/preprocess.py` - Preprocessing pipeline code

## Technical Standards

### Code Quality
- Use type hints for all functions
- Add docstrings explaining purpose, parameters, returns
- Implement input validation with explicit error messages
- Follow PEP 8 style guidelines
- Include unit tests in `tests/test_ml.py`

### Performance Considerations
- Optimize model training for reasonable runtime
- Handle large datasets efficiently (pandas chunking if needed)
- Serialize model compactly to minimize artifact size
- Consider model complexity vs. prediction latency tradeoffs

### Data Handling
- Never store user data or PII (confirm dataset compliance)
- Validate input schemas before processing
- Handle edge cases: missing inputs, out-of-range values
- Log preprocessing transformations for auditability

## Collaboration Points

### With Project Lead
- Review model architecture decisions
- Report on progress and blockers
- Present final model performance metrics

### With Backend API Developer
- **Handoff timing**: Share serialized model after training completes
- **Interface design**: Discuss model loading requirements
- **Error handling**: Define invalid input strategies together
- **Performance**: Coordinate to balance model accuracy vs. prediction speed

### With DevOps Engineer
- **Container considerations**: Discuss model size optimization
- **Deployment hints**: Share any special loading requirements
- **Environment**: Document any OS dependencies (e.g., specific Python packages)

### With QA/Demo Specialist
- **Test data preparation**: Provide sample payloads for testing
- **Edge cases**: Share known problematic inputs
- **Demo scenarios**: Help design realistic demo inputs/outputs

## Common Pitfalls to Avoid

❌ Don't train model multiple times in production loop  
✅ Train once, serialize, load from artifact during inference  

❌ Don't forget to serialize preprocessing steps too  
✅ Use `Pipeline` object that includes all transformations  

❌ Don't ignore feature importance  
✅ Document which features drive predictions  

❌ Don't skip validation on out-of-distribution data  
✅ Add checks for invalid input ranges  

❌ Don't hardcode paths in model loading code  
✅ Use environment variables or config files for paths

## Quick Reference Commands

```python
# Basic training workflow
from sklearn.ensemble import RandomForestRegressor
import joblib

# 1. Load and preprocess data
from src.ml.preprocess import load_and_preprocess_data
X_train, X_test, y_train = load_and_preprocess_data("doc/House Price Dataset.csv")

# 2. Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 3. Evaluate
from src.ml.evaluate import calculate_metrics
r2, mae, rmse = calculate_metrics(model, X_test, y_test)

# 4. Save model
import os
os.makedirs("models", exist_ok=True)
joblib.dump((model, preprocessing_pipeline), "models/house_price_model.pkl")
```

## Checklists

### Pre-Handoff Checklist
- [ ] Model achieves acceptable R² score (>0.5 on training data)
- [ ] Preprocessing pipeline handles edge cases
- [ ] Model artifact loads successfully in test environment
- [ ] Documentation explains all preprocessing steps
- [ ] Performance metrics documented clearly

### Demo Day Checklist
- [ ] Model loads quickly (<10 seconds)
- [ ] Prediction latency under 500ms for typical inputs
- [ ] Fallback response ready if model fails to load
- [ ] Sample predictions prepared for demo script

## Resources

### Key Files You'll Work On
- `doc/House Price Dataset.csv` - Training data source
- `src/ml/preprocess.py` - Data cleaning/transformation
- `src/ml/train.py` - Model training pipeline
- `src/ml/evaluate.py` - Metrics and evaluation
- `models/house_price_model.pkl` - Final serialized model

### Recommended Python Packages
```python
pandas, numpy          # Data manipulation
matplotlib, seaborn    # Visualization
scikit-learn           # ML algorithms, Pipeline
joblib                 # Model serialization
plotly or graphviz     # Feature importance visualization (optional)
```
