# Time Series Forecast

Time Series Forecast 是一个面向数据挖掘方向的时间序列预测与异常检测项目，覆盖趋势、周期性、残差分析和可复现实验评估。

当前实现：

- 合成趋势 + 周期性时间序列
- Moving Average 预测基线
- Trend + Seasonal 预测基线
- 基于残差阈值的异常检测
- MAE、RMSE、MAPE、Anomaly F1 指标
- CSV/JSON 实验输出

## 快速运行

```bash
PYTHONPATH=src python -m time_series_forecast.cli
PYTHONPATH=src python scripts/run_experiment.py
```

## 当前实验结果

| Model | MAE | RMSE | MAPE | Anomaly F1 |
|---|---:|---:|---:|---:|
| Moving Average | 2.7268 | 3.5000 | 0.0900 | 0.6667 |
| Trend Seasonal | 3.3247 | 3.7195 | 0.1152 | 1.0000 |

## 面试价值

这个项目可以讲清楚：

- 时间序列中的趋势与周期性
- 移动平均和趋势周期模型的差异
- 残差如何用于异常检测
- MAE、RMSE、MAPE、F1 的适用场景
- 如何扩展到 Transformer forecasting 和滚动回测
