# Architecture

```mermaid
flowchart LR
    Data["Time-Series Data"] --> Split["Train / Validation Split"]
    Split --> MA["Moving Average"]
    Split --> TS["Trend Seasonal"]
    MA --> Residual["Residual Analysis"]
    TS --> Residual
    Residual --> Anomaly["Threshold Anomaly Detection"]
    Anomaly --> Metrics["MAE / RMSE / MAPE / F1"]
    Metrics --> Report["CSV / JSON Reports"]
```

## Modules

| Module | File | Responsibility |
|---|---|---|
| Data | `data.py` | Generate trend + seasonality series |
| Models | `models.py` | Forecast with moving average and trend-seasonal baselines |
| Anomaly | `anomaly.py` | Detect anomalies from residual threshold |
| Metrics | `metrics.py` | MAE, RMSE, MAPE, F1 |
| Experiment | `experiment.py` | Run baseline and export reports |
| CLI | `cli.py` | Command-line execution |

