from __future__ import annotations

import csv
import json
from pathlib import Path

from .anomaly import residual_threshold
from .data import generate_series, split_series, write_series
from .metrics import f1_score, mae, mape, rmse
from .models import MovingAverageForecaster, TrendSeasonalForecaster


def run_baseline(output_dir: Path) -> list[dict[str, float | str]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = generate_series()
    train, valid = split_series(rows)
    write_series(train, output_dir / "train.csv")
    write_series(valid, output_dir / "valid.csv")

    actual = [point.value for point in valid]
    labels = [point.is_anomaly for point in valid]
    models = {
        "moving_average": MovingAverageForecaster(),
        "trend_seasonal": TrendSeasonalForecaster(),
    }
    results: list[dict[str, float | str]] = []
    forecast_dump = {}
    for name, model in models.items():
        preds = model.predict(train, len(valid))
        anomaly_pred, threshold = residual_threshold(actual, preds)
        results.append(
            {
                "model": name,
                "mae": round(mae(actual, preds), 4),
                "rmse": round(rmse(actual, preds), 4),
                "mape": round(mape(actual, preds), 4),
                "anomaly_f1": round(f1_score(labels, anomaly_pred), 4),
                "threshold": round(threshold, 4),
            }
        )
        forecast_dump[name] = [{"t": point.t, "actual": point.value, "pred": round(pred, 4), "is_anomaly": point.is_anomaly} for point, pred in zip(valid, preds)]

    with (output_dir / "metrics.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["model", "mae", "rmse", "mape", "anomaly_f1", "threshold"])
        writer.writeheader()
        writer.writerows(results)
    with (output_dir / "forecast.json").open("w", encoding="utf-8") as handle:
        json.dump(forecast_dump, handle, indent=2)
        handle.write("\n")
    return results

