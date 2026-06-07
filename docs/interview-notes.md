# Interview Notes

## 60-Second Pitch

I built a time-series forecasting and anomaly detection lab to show the full data-mining workflow: synthetic trend-seasonality data, train/validation split, forecasting baselines, residual analysis, anomaly detection, and MAE/RMSE/MAPE/F1 evaluation.

## STAR Version

Situation: Time-series monitoring needs both accurate forecasting and reliable anomaly detection.

Task: Build a reproducible pipeline that compares forecasting baselines and converts residuals into anomaly alerts.

Action: Implemented moving-average forecasting, trend-seasonal forecasting, residual thresholding, MAE/RMSE/MAPE/F1 metrics, CLI execution, and CSV/JSON reports.

Result: Delivered a runnable data-mining project with clear algorithm documentation and a path toward rolling backtests and Transformer-based forecasting.

## Common Questions

### Why compare MAE and RMSE?

MAE is robust and easy to interpret, while RMSE penalizes large errors more strongly.

### Why use residuals for anomaly detection?

Residuals measure how far observations deviate from expected behavior, which makes them natural anomaly scores.

### What is the next improvement?

Add rolling-window backtesting, stronger forecasting models, and visual explanations for anomaly alerts.

