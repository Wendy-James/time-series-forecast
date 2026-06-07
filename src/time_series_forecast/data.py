from __future__ import annotations

import csv
import math
import random
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Point:
    t: int
    value: float
    is_anomaly: int


def generate_series(n: int = 120, seed: int = 42) -> list[Point]:
    rng = random.Random(seed)
    anomaly_points = {45, 76, 98}
    rows: list[Point] = []
    for t in range(n):
        trend = 0.08 * t
        weekly = 3.5 * math.sin(2 * math.pi * t / 7)
        noise = rng.uniform(-0.8, 0.8)
        value = 20 + trend + weekly + noise
        is_anomaly = 1 if t in anomaly_points else 0
        if is_anomaly:
            value += 8.0 if t != 76 else -7.5
        rows.append(Point(t=t, value=round(value, 4), is_anomaly=is_anomaly))
    return rows


def split_series(rows: list[Point], train_ratio: float = 0.75) -> tuple[list[Point], list[Point]]:
    cutoff = int(len(rows) * train_ratio)
    return rows[:cutoff], rows[cutoff:]


def write_series(rows: list[Point], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["t", "value", "is_anomaly"])
        writer.writeheader()
        for row in rows:
            writer.writerow(row.__dict__)

