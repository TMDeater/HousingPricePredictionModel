# Housing Price Model Card

## Model

- Algorithm: Linear Regression
- Preprocessing: StandardScaler followed by LinearRegression
- Artifact: `models/house_price_model.pkl`
- Target: `price`

## Features

1. `square_footage`
2. `bedrooms`
3. `bathrooms`
4. `year_built`
5. `lot_size`
6. `distance_to_city_center`
7. `school_rating`

## Training

The attached 50-row dataset is split with 40 training rows and 10 holdout rows
using a fixed random seed of `42`.

## Reported Holdout Metrics

| Metric | Value |
|---|---:|
| R² | 0.9811 |
| MAE | 7916.20 |
| RMSE | 10277.05 |

## Limitations

- The 50-row sample is too small to establish real-world production accuracy.
- Predictions should be interpreted within the attached dataset's feature ranges.
- The model is not calibrated for external markets or materially different housing data.
- The artifact includes the fitted preprocessing and regression pipeline.
