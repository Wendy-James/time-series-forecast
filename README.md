# Time Series Forecast

Time Series Forecast is a data-mining project focused on forecasting, trend/seasonality modeling, residual-based anomaly detection, and reproducible evaluation.

It implements:

- synthetic trend + seasonality time-series generation
- moving-average forecasting baseline
- trend-seasonal forecasting baseline
- residual threshold anomaly detection
- MAE, RMSE, MAPE, and anomaly F1 metrics
- CSV/JSON experiment outputs

## Why This Project

Time-series forecasting is common in monitoring, operations, finance, and recommendation systems. This project shows the full workflow from data generation to forecasting, residual analysis, anomaly detection, and metric reporting.

## Quick Start

```bash
PYTHONPATH=src python -m time_series_forecast.cli
PYTHONPATH=src python scripts/run_experiment.py
```

## Current Results

Results are generated into:

- `experiments/baseline/metrics.csv`
- `experiments/baseline/forecast.json`

| Model | MAE | RMSE | MAPE | Anomaly F1 |
|---|---:|---:|---:|---:|
| Moving Average | 2.7268 | 3.5000 | 0.0900 | 0.6667 |
| Trend Seasonal | 3.3247 | 3.7195 | 0.1152 | 1.0000 |

## Project Highlights

- Models trend and seasonality explicitly.
- Compares simple forecasting baselines under the same validation split.
- Uses residuals for anomaly detection and reports F1.
- Keeps outputs reproducible and easy to inspect.

## Optimization Plan

1. Add ARIMA / Prophet-style baseline.
2. Add Transformer-style forecasting model.
3. Add rolling-window backtesting.
4. Add anomaly explanation reports.
5. Add visual charts for actual vs predicted values.
