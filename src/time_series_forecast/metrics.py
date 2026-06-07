from __future__ import annotations

import math


def mae(y_true: list[float], y_pred: list[float]) -> float:
    return sum(abs(a - b) for a, b in zip(y_true, y_pred)) / max(len(y_true), 1)


def rmse(y_true: list[float], y_pred: list[float]) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / max(len(y_true), 1))


def mape(y_true: list[float], y_pred: list[float]) -> float:
    return sum(abs((a - b) / a) for a, b in zip(y_true, y_pred) if a != 0) / max(len(y_true), 1)


def f1_score(labels: list[int], preds: list[int]) -> float:
    tp = sum(1 for a, b in zip(labels, preds) if a == 1 and b == 1)
    fp = sum(1 for a, b in zip(labels, preds) if a == 0 and b == 1)
    fn = sum(1 for a, b in zip(labels, preds) if a == 1 and b == 0)
    precision = tp / max(tp + fp, 1)
    recall = tp / max(tp + fn, 1)
    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)

