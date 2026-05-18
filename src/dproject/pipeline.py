from __future__ import annotations

from pathlib import Path

import pandas as pd


CURRENT_MONTH_START = pd.Timestamp("2026-05-01")
CURRENT_MONTH_CUTOFF_START = CURRENT_MONTH_START.replace(day=17)
TARGET_YEAR = 2026


def _parse_quantity(series: pd.Series) -> pd.Series:
    return (
        series.astype(str)
        .str.replace(" ", "", regex=False)
        .str.replace(".", "", regex=False)
        .replace({"-": "0", "": "0", "nan": "0"})
        .pipe(pd.to_numeric, errors="coerce")
        .fillna(0)
    )


def _load_planning(planning_path: Path, scope_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    planning = pd.read_csv(planning_path, sep=";", encoding="utf-8-sig", dtype=str)
    planning.columns = planning.columns.str.strip()
    planning["Plant"] = pd.to_numeric(planning["Plant"], errors="coerce").astype("Int64")
    planning["Code moi"] = pd.to_numeric(planning["Code mới"], errors="coerce").astype("Int64")
    planning["Sum"] = _parse_quantity(planning["Sum"])

    scope = pd.read_csv(scope_path)
    scope = scope.rename(columns={"Code mới": "Code moi"})

    planning_filtered = (
        planning.merge(scope, on=["Plant", "Code moi"], how="inner")
        .loc[lambda df: df["Sum"] > 0]
        .copy()
    )

    date_columns = planning.columns[planning.columns.get_loc("1-Jun") :].tolist()
    planning_events = (
        planning_filtered.melt(
            id_vars=["Plant", "Code moi", "PIC", "Material Description", "Sum"],
            value_vars=date_columns,
            var_name="Plan Delivery Date",
            value_name="Planned Quantity",
        )
        .dropna(subset=["Planned Quantity"])
        .copy()
    )
    planning_events["Planned Quantity"] = _parse_quantity(planning_events["Planned Quantity"])
    planning_events = planning_events.loc[planning_events["Planned Quantity"] > 0].copy()
    planning_events["Plan Delivery Date parsed"] = pd.to_datetime(
        planning_events["Plan Delivery Date"] + f"-{TARGET_YEAR}",
        format="%d-%b-%Y",
        errors="coerce",
    )
    return planning_filtered, planning_events


def _load_pending_po(pending_po_path: Path) -> pd.DataFrame:
    pending_po = pd.read_csv(pending_po_path, sep=";", encoding="utf-8-sig", dtype=str)
    pending_po.columns = pending_po.columns.str.strip()
    pending_po["Plant"] = pd.to_numeric(pending_po["Plant"], errors="coerce").astype("Int64")
    pending_po["Material"] = pd.to_numeric(pending_po["Material"], errors="coerce").astype("Int64")
    pending_po["Delivery Date parsed"] = pd.to_datetime(
        pending_po["Delivery Date"],
        format="%d/%m/%y",
        errors="coerce",
    )
    pending_po["Still to be delivered (qty) parsed"] = _parse_quantity(
        pending_po["Still to be delivered (qty)"]
    )
    return pending_po


def _load_current_month_tracking(path: Path) -> pd.DataFrame:
    tracking = pd.read_csv(path, sep=";", encoding="utf-8-sig", dtype=str, skiprows=[1])
    tracking.columns = tracking.columns.str.strip()
    tracking["Plant code"] = pd.to_numeric(tracking["Plant code"], errors="coerce").astype("Int64")
    tracking["Material"] = pd.to_numeric(tracking["Material"], errors="coerce").astype("Int64")
    tracking["Ngay giao hang parsed"] = pd.to_datetime(
        tracking["Ngày giao hàng"],
        format="%d/%m/%y",
        errors="coerce",
    )
    tracking["So luong parsed"] = _parse_quantity(tracking["Số lượng"])
    return tracking


def _resolve_pending_po_plant(planning_plant: int, plant_mapping: pd.DataFrame) -> int:
    override = plant_mapping.loc[
        plant_mapping["Planning Plant"] == planning_plant,
        "Pending PO Plant",
    ]
    return int(override.iloc[0]) if not override.empty else int(planning_plant)


def _prepare_next_month_candidates(
    pending_rows: pd.DataFrame,
    blacklist: pd.DataFrame,
    current_month_rows: pd.DataFrame,
) -> pd.DataFrame:
    pending_after_zero = pending_rows.loc[
        pending_rows["Still to be delivered (qty) parsed"] > 0
    ].copy()
    pending_after_blacklist = (
        pending_after_zero.loc[
            ~pending_after_zero["Purchasing Document"].isin(blacklist["Purchasing Document"])
        ]
        .sort_values("Delivery Date parsed")
        .reset_index(drop=True)
        .copy()
    )

    remaining_current_month_quantity = current_month_rows["So luong parsed"].sum()
    quantity_already_removed_before_consumption = (
        pending_after_zero.loc[
            pending_after_zero["Purchasing Document"].isin(blacklist["Purchasing Document"]),
            "Still to be delivered (qty) parsed",
        ].sum()
    )
    current_month_quantity_to_allocate = max(
        remaining_current_month_quantity - quantity_already_removed_before_consumption,
        0,
    )
    consumed_quantities: list[float] = []
    remaining_quantities: list[float] = []
    for pending_quantity in pending_after_blacklist["Still to be delivered (qty) parsed"]:
        consumed_quantity = min(pending_quantity, current_month_quantity_to_allocate)
        consumed_quantities.append(consumed_quantity)
        remaining_quantities.append(pending_quantity - consumed_quantity)
        current_month_quantity_to_allocate -= consumed_quantity

    pending_after_blacklist["Consumed by Current Month Quantity"] = consumed_quantities
    pending_after_blacklist["Remaining Quantity After Current Month"] = remaining_quantities

    candidates = pending_after_blacklist.loc[
        pending_after_blacklist["Remaining Quantity After Current Month"] > 0
    ].copy()
    candidates["Still to be delivered (qty) parsed"] = candidates[
        "Remaining Quantity After Current Month"
    ]
    return candidates


def _allocate_pending_to_planning(
    planning_events: pd.DataFrame,
    pending_candidates: pd.DataFrame,
    planning_plant: int,
    material_code: int,
) -> list[dict[str, object]]:
    sorted_planning = planning_events.sort_values("Plan Delivery Date parsed").reset_index(drop=True)
    sorted_pending = pending_candidates.sort_values("Delivery Date parsed").reset_index(drop=True)

    if sorted_planning.empty or sorted_pending.empty:
        return []

    allocation_rows: list[dict[str, object]] = []
    planning_index = 0
    remaining_planning_quantity = sorted_planning.loc[planning_index, "Planned Quantity"]

    for _, pending_row in sorted_pending.iterrows():
        remaining_pending_quantity = pending_row["Still to be delivered (qty) parsed"]
        while remaining_pending_quantity > 0 and planning_index < len(sorted_planning):
            planning_row = sorted_planning.loc[planning_index]
            allocated_quantity = min(remaining_pending_quantity, remaining_planning_quantity)
            allocation_row = pending_row.to_dict()
            allocation_row.update(
                {
                    "Planning Plant": planning_plant,
                    "Code moi": material_code,
                    "Plan Delivery Date": planning_row["Plan Delivery Date"],
                    "Plan Delivery Date parsed": planning_row["Plan Delivery Date parsed"],
                    "Planned Quantity": planning_row["Planned Quantity"],
                    "Allocated Quantity": allocated_quantity,
                }
            )
            allocation_rows.append(allocation_row)
            remaining_pending_quantity -= allocated_quantity
            remaining_planning_quantity -= allocated_quantity
            if remaining_planning_quantity == 0:
                planning_index += 1
                if planning_index < len(sorted_planning):
                    remaining_planning_quantity = sorted_planning.loc[
                        planning_index,
                        "Planned Quantity",
                    ]
    return allocation_rows


def build_next_month_tracking_records(
    *,
    planning_path: Path,
    pending_po_path: Path,
    current_month_tracking_path: Path,
    planning_scope_path: Path,
    plant_mapping_path: Path,
    po_blacklist_path: Path,
) -> pd.DataFrame:
    _, planning_events = _load_planning(planning_path, planning_scope_path)
    pending_po = _load_pending_po(pending_po_path)
    current_month_tracking = _load_current_month_tracking(current_month_tracking_path)
    plant_mapping = pd.read_csv(plant_mapping_path)
    po_blacklist = pd.read_csv(po_blacklist_path, dtype=str)

    allocations: list[dict[str, object]] = []
    for (planning_plant, material_code), group_events in planning_events.groupby(
        ["Plant", "Code moi"],
        sort=True,
    ):
        pending_po_plant = _resolve_pending_po_plant(int(planning_plant), plant_mapping)
        matching_pending = pending_po.loc[
            (pending_po["Plant"] == pending_po_plant)
            & (pending_po["Material"] == material_code)
        ].copy()
        matching_current_month = current_month_tracking.loc[
            (current_month_tracking["Plant code"] == pending_po_plant)
            & (current_month_tracking["Material"] == material_code)
            & (current_month_tracking["Ngay giao hang parsed"] >= CURRENT_MONTH_CUTOFF_START)
        ].copy()
        candidates = _prepare_next_month_candidates(
            matching_pending,
            po_blacklist,
            matching_current_month,
        )
        allocations.extend(
            _allocate_pending_to_planning(
                group_events,
                candidates,
                int(planning_plant),
                int(material_code),
            )
        )

    result = pd.DataFrame(allocations)
    if result.empty:
        return result
    result = result.sort_values(
        ["Planning Plant", "Code moi", "Plan Delivery Date parsed", "Delivery Date parsed"]
    ).reset_index(drop=True)
    return result.rename(columns={"Code moi": "Code mới"})
