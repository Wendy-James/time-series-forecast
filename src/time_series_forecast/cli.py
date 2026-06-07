from __future__ import annotations

from pathlib import Path

from .experiment import run_baseline


def main() -> None:
    rows = run_baseline(Path("experiments/baseline"))
    print("model,mae,rmse,mape,anomaly_f1,threshold")
    for row in rows:
        print(f"{row['model']},{row['mae']},{row['rmse']},{row['mape']},{row['anomaly_f1']},{row['threshold']}")


if __name__ == "__main__":
    main()

