from pathlib import Path

from dproject.pipeline import build_next_month_tracking_records


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    result = build_next_month_tracking_records(
        planning_path=ROOT / "sample-data" / "01_planning.csv",
        pending_po_path=ROOT / "sample-data" / "02_pending_po.csv",
        current_month_tracking_path=ROOT / "sample-data" / "03_current_month_tracking_records.csv",
        planning_scope_path=ROOT / "config" / "planning_item_scope.csv",
        plant_mapping_path=ROOT / "config" / "plant_mapping.csv",
        po_blacklist_path=ROOT / "config" / "po_blacklist.csv",
    )
    output_path = ROOT / "sample-data" / "04_next_month_tracking_record.csv"
    result.to_csv(output_path, index=False)
    print(f"Wrote {len(result)} rows to {output_path}")


if __name__ == "__main__":
    main()
