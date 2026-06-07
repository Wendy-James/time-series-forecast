from pathlib import Path

from time_series_forecast.experiment import run_baseline


if __name__ == "__main__":
    run_baseline(Path("experiments/baseline"))
    print("Wrote experiments/baseline/metrics.csv and forecast.json")

