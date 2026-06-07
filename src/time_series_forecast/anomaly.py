from __future__ import annotations


def residual_threshold(y_true: list[float], y_pred: list[float], multiplier: float = 1.5) -> tuple[list[int], float]:
    residuals = [abs(a - b) for a, b in zip(y_true, y_pred)]
    mean = sum(residuals) / max(len(residuals), 1)
    variance = sum((value - mean) ** 2 for value in residuals) / max(len(residuals), 1)
    threshold = mean + multiplier * (variance ** 0.5)
    return [1 if value >= threshold else 0 for value in residuals], threshold

