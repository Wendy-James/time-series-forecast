# Experiments

Run:

```bash
PYTHONPATH=src python scripts/run_experiment.py
```

Generated files:

- `experiments/baseline/train.csv`
- `experiments/baseline/valid.csv`
- `experiments/baseline/metrics.csv`
- `experiments/baseline/forecast.json`

## Experiment Log

| Date | Model | MAE | RMSE | MAPE | Anomaly F1 |
|---|---|---:|---:|---:|---:|
| 2026-06-07 | Moving Average | 2.7268 | 3.5000 | 0.0900 | 0.6667 |
| 2026-06-07 | Trend Seasonal | 3.3247 | 3.7195 | 0.1152 | 1.0000 |

## Next Experiments

1. Add rolling-window backtesting.
2. Add Transformer-style forecasting.
3. Add anomaly explanation report.
4. Add visualization for actual vs predicted values.
5. Compare threshold search strategies.
