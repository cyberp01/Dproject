from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dproject.pipeline import build_next_month_tracking_records


DEFAULT_PLANNING_FILENAME = "01_planning.csv"
DEFAULT_PENDING_PO_FILENAME = "02_pending_po.csv"
DEFAULT_CURRENT_MONTH_TRACKING_FILENAME = "03_current_month_tracking_records.csv"
DEFAULT_OUTPUT_FILENAME = "04_next_month_tracking_record.csv"


def _runtime_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path.cwd()


def _default_paths(base_dir: Path) -> dict[str, Path]:
    input_dir = base_dir / "input"
    config_dir = base_dir / "config"
    output_dir = base_dir / "output"
    return {
        "planning_path": input_dir / DEFAULT_PLANNING_FILENAME,
        "pending_po_path": input_dir / DEFAULT_PENDING_PO_FILENAME,
        "current_month_tracking_path": input_dir / DEFAULT_CURRENT_MONTH_TRACKING_FILENAME,
        "planning_scope_path": config_dir / "planning_item_scope.csv",
        "plant_mapping_path": config_dir / "plant_mapping.csv",
        "po_blacklist_path": config_dir / "po_blacklist.csv",
        "output_path": output_dir / DEFAULT_OUTPUT_FILENAME,
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="DProject",
        description="Generate next-month delivery tracking records.",
    )
    parser.add_argument(
        "--base-dir",
        type=Path,
        default=_runtime_base_dir(),
        help="Runtime folder containing input, config, and output directories.",
    )
    parser.add_argument("--planning", type=Path, help="Path to Planning Schedule CSV.")
    parser.add_argument("--pending-po", type=Path, help="Path to Pending PO CSV.")
    parser.add_argument(
        "--current-month-tracking",
        type=Path,
        help="Path to Current Month Tracking Records CSV.",
    )
    parser.add_argument("--planning-scope", type=Path, help="Path to planning_item_scope.csv.")
    parser.add_argument("--plant-mapping", type=Path, help="Path to plant_mapping.csv.")
    parser.add_argument("--po-blacklist", type=Path, help="Path to po_blacklist.csv.")
    parser.add_argument("--output", type=Path, help="Output CSV path.")
    return parser


def _resolve_paths(args: argparse.Namespace) -> dict[str, Path]:
    base_dir = args.base_dir.resolve()
    paths = _default_paths(base_dir)
    overrides = {
        "planning_path": args.planning,
        "pending_po_path": args.pending_po,
        "current_month_tracking_path": args.current_month_tracking,
        "planning_scope_path": args.planning_scope,
        "plant_mapping_path": args.plant_mapping,
        "po_blacklist_path": args.po_blacklist,
        "output_path": args.output,
    }
    for key, value in overrides.items():
        if value is not None:
            paths[key] = value.resolve()
    return paths


def _validate_inputs(paths: dict[str, Path]) -> list[str]:
    errors: list[str] = []
    for label, path in [
        ("Planning Schedule CSV", paths["planning_path"]),
        ("Pending PO CSV", paths["pending_po_path"]),
        ("Current Month Tracking Records CSV", paths["current_month_tracking_path"]),
        ("Planning Item Scope CSV", paths["planning_scope_path"]),
        ("Plant Mapping CSV", paths["plant_mapping_path"]),
        ("PO Blacklist CSV", paths["po_blacklist_path"]),
    ]:
        if not path.exists():
            errors.append(f"Missing {label}: {path}")
    return errors


def run(args: argparse.Namespace) -> int:
    paths = _resolve_paths(args)
    errors = _validate_inputs(paths)
    if errors:
        print("Cannot build next-month tracking records.", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 2

    output_path = paths["output_path"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result = build_next_month_tracking_records(
        planning_path=paths["planning_path"],
        pending_po_path=paths["pending_po_path"],
        current_month_tracking_path=paths["current_month_tracking_path"],
        planning_scope_path=paths["planning_scope_path"],
        plant_mapping_path=paths["plant_mapping_path"],
        po_blacklist_path=paths["po_blacklist_path"],
    )
    result.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"Wrote {len(result)} rows to {output_path}")
    return 0


def main() -> None:
    raise SystemExit(run(_parser().parse_args()))


if __name__ == "__main__":
    main()
