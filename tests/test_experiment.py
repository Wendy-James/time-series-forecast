from pathlib import Path

from time_series_forecast.experiment import run_baseline


def test_time_series_baseline_runs(tmp_path: Path) -> None:
    rows = run_baseline(tmp_path)
    assert {row["model"] for row in rows} == {"moving_average", "trend_seasonal"}
    assert (tmp_path / "metrics.csv").exists()
    assert (tmp_path / "forecast.json").exists()

