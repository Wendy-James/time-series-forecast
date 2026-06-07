from __future__ import annotations

from dataclasses import dataclass

from .data import Point


@dataclass
class MovingAverageForecaster:
    window: int = 7

    def predict(self, history: list[Point], horizon: int) -> list[float]:
        values = [point.value for point in history]
        preds = []
        rolling = values[:]
        for _ in range(horizon):
            pred = sum(rolling[-self.window :]) / min(len(rolling), self.window)
            preds.append(pred)
            rolling.append(pred)
        return preds


@dataclass
class TrendSeasonalForecaster:
    season: int = 7

    def predict(self, history: list[Point], horizon: int) -> list[float]:
        first = history[0].value
        last = history[-1].value
        slope = (last - first) / max(len(history) - 1, 1)
        seasonal = {}
        for offset in range(self.season):
            bucket = [point.value - slope * point.t for point in history if point.t % self.season == offset]
            seasonal[offset] = sum(bucket) / max(len(bucket), 1)
        start = history[-1].t + 1
        return [seasonal[(start + i) % self.season] + slope * (start + i) for i in range(horizon)]

