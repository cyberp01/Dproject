from __future__ import annotations

from argparse import Namespace
from pathlib import Path
from shutil import copyfile

import pandas as pd

from dproject.cli import run


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _args(base_dir: Path) -> Namespace:
    return Namespace(
        base_dir=base_dir,
        planning=None,
        pending_po=None,
        current_month_tracking=None,
        planning_scope=None,
        plant_mapping=None,
        po_blacklist=None,
        output=None,
    )


def test_cli_reports_missing_runtime_files(tmp_path: Path, capsys) -> None:
    exit_code = run(_args(tmp_path))

    captured = capsys.readouterr()
    assert exit_code == 2
    assert "Cannot build next-month tracking records." in captured.err
    assert "Missing Planning Schedule CSV" in captured.err
    assert "Missing PO Blacklist CSV" in captured.err


def test_cli_runs_against_packaged_runtime_layout(tmp_path: Path) -> None:
    input_dir = tmp_path / "input"
    config_dir = tmp_path / "config"
    input_dir.mkdir()
    config_dir.mkdir()

    for filename in [
        "01_planning.csv",
        "02_pending_po.csv",
        "03_current_month_tracking_records.csv",
    ]:
        copyfile(PROJECT_ROOT / "sample-data" / filename, input_dir / filename)

    for filename in [
        "planning_item_scope.csv",
        "plant_mapping.csv",
        "po_blacklist.csv",
    ]:
        copyfile(PROJECT_ROOT / "config" / filename, config_dir / filename)

    exit_code = run(_args(tmp_path))

    output_path = tmp_path / "output" / "04_next_month_tracking_record.csv"
    assert exit_code == 0
    assert output_path.exists()
    assert len(pd.read_csv(output_path)) == 143
