# Source Reading Notes

## Reading Goal

This project covers forecasting and anomaly detection in one reproducible pipeline. The source code is structured around data generation, baseline models, residual-based anomaly detection, metrics, and experiment reporting.

## Entry Points

| File | Responsibility |
|---|---|
| `src/time_series_forecast/cli.py` | CLI entry for the baseline experiment |
| `scripts/run_experiment.py` | Reproducible experiment command |
| `src/time_series_forecast/experiment.py` | End-to-end forecasting, anomaly detection, and report writing |

## Core Algorithm Files

| File | What To Explain In Interviews |
|---|---|
| `data.py` | Synthetic time-series generation with trend, seasonality, and anomalies |
| `models.py` | Moving average and trend-seasonal forecasting baselines |
| `anomaly.py` | Residual thresholding and anomaly prediction |
| `metrics.py` | MAE, RMSE, MAPE, and anomaly F1 |
| `experiment.py` | Comparison between forecasting baselines and anomaly detection outputs |

## Data Flow

```text
time-series samples
  -> train / validation split
  -> forecasting baseline
  -> residual calculation
  -> anomaly thresholding
  -> MAE / RMSE / MAPE / F1
  -> CSV and JSON reports
```

## Interview Takeaways

- Forecasting quality and anomaly detection quality should be evaluated separately.
- Trend and seasonality baselines are useful before introducing heavier models.
- Residual thresholding is interpretable and easy to explain to interviewers.
- The project can extend toward rolling backtests, feature-based alerts, and Transformer forecasting.
