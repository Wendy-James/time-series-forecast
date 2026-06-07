# Algorithm Notes

## Forecasting Problem

Given historical values:

```text
y_1, y_2, ..., y_t
```

predict future values:

```text
y_{t+1}, ..., y_{t+h}
```

## Moving Average

Moving average predicts the next value using the recent window mean.

It is simple and stable, but it can lag behind trend changes and does not explicitly model seasonality.

## Trend-Seasonal Baseline

The trend-seasonal baseline estimates:

- linear trend from first to last training point
- seasonal bucket average by time index modulo season length

This is useful for explaining how trend and repeated patterns affect forecasts.

## Anomaly Detection

Anomaly score is based on absolute residual:

```text
residual = abs(actual - prediction)
```

A point is flagged when residual exceeds:

```text
mean(residuals) + k * std(residuals)
```

## Metrics

| Metric | Meaning |
|---|---|
| MAE | Average absolute forecast error |
| RMSE | Penalizes larger errors more strongly |
| MAPE | Relative percentage error |
| F1 | Anomaly detection precision/recall balance |

