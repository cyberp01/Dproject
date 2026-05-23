# Requirements

## Functional Requirements

### FR-001: Ingest monthly planning schedule data
Description:
- The tool should accept a Planning Schedule Workbook for the target delivery month.

Acceptance Criteria:
- The tool can read the workbook structure required for the monthly workflow once the expected fields are defined.
- Missing or malformed required planning fields fail with clear validation errors.

### FR-002: Select records managed by Sarah
Description:
- The tool should filter Planning records to the items that belong to Sarah's maintained scope.

Acceptance Criteria:
- Sarah's maintained Planning Item Scope is represented as `Plant` and `Code mới` pairs.
- Only Planning records whose `Plant` and `Code mới` pair appears in the maintained scope are eligible for downstream output.
- Planning records with `Sum <= 0` are excluded from downstream output.
- The filtering rule is documented and independently testable.
- The filter design should allow a future optional `PIC == "ĐOAN"` inclusion rule without requiring a rewrite of the main filtering flow.

### FR-003: Derive planned delivery events from Planning day columns
Description:
- The tool should interpret the date columns after `Sum` as the detailed delivery schedule for each retained Planning record.

Acceptance Criteria:
- Each positive numeric cell under a delivery-date column is treated as one planned delivery event.
- The date comes from the column header and the planned quantity comes from the cell value.
- Quantity parsing preserves source formatting conventions such as thousands separators.
- `Sum` is treated as a row-level aggregate and not as a replacement for the day-level delivery schedule.

### FR-004: Ingest pending purchase order data
Description:
- The tool should accept a Pending PO Export from SAP for PO enrichment.

Acceptance Criteria:
- The tool can read the required pending PO fields once they are defined.
- Missing or malformed required PO fields fail with clear validation errors.

### FR-005: Map plant codes across Planning and Pending PO data
Description:
- The tool should use a maintained Plant Mapping as an override when matching Planning records to Pending PO records.

Acceptance Criteria:
- The initial maintained mappings include `1200 -> 1102` and `2100 -> 2101`.
- If a Planning plant appears in the Plant Mapping, the mapped Pending PO plant is used for cross-source matching.
- If a Planning plant does not appear in the Plant Mapping, cross-source matching falls back to the original Planning plant code for exact same-plant matching.
- The design supports deleting obsolete mapping rows once the source systems are aligned.

### FR-006: Enrich planning records with PO information
Description:
- The tool should merge relevant pending PO data into the filtered planning records.

Acceptance Criteria:
- Matching logic is explicit and testable once business keys are defined.
- PO-related fields such as PO code and PO line are populated according to the documented rules.
- Unmatched or ambiguous records are handled explicitly rather than silently ignored.

### FR-007: Prepare Pending PO candidates for matching
Description:
- The tool should normalize and filter Pending PO candidates before they are used for enrichment.

Acceptance Criteria:
- Pending PO candidates are sorted by `Delivery Date` from oldest to newest.
- Removal rules are applied in this priority order:
  1. `REMOVE_ZERO_PENDING_QTY`
  2. `REMOVE_BLACKLISTED_PO`
  3. `REMOVE_PO_COVERED_BY_CURRENT_MONTH_TRACKING`
- Rows with `Still to be delivered (qty) = 0` are excluded by `REMOVE_ZERO_PENDING_QTY`.
- Rows whose purchasing document appears in the maintained PO Blacklist are excluded by `REMOVE_BLACKLISTED_PO`.
- Experimental current behavior: PO Blacklist quantities are not subtracted from current-month tracking quantity before current-month consumption.
- Remaining current-month tracking quantity may consume earliest Pending PO rows via `REMOVE_PO_COVERED_BY_CURRENT_MONTH_TRACKING`.
- The initial PO Blacklist includes `4100002140`.

### FR-008: Reconcile excluded Pending PO quantities with current-month tracking
Description:
- The tool should support checking excluded Pending PO rows against Current Month Tracking Records for the remainder of the current month.

Acceptance Criteria:
- Rows excluded by the current-month date window, PO Blacklist, and current-month candidate-consumption step can be summarized for reconciliation.
- Excluded Pending PO rows retain the rule that removed them for auditability.
- Current Month Tracking Records from the 17th day through the last day of the current month can be summarized by plant and material.
- The reconciliation compares removed Pending PO quantity with current-month tracking quantity for matching plant and material.
- During the current PO Blacklist experiment, blacklist quantities should be reported separately and should not offset the quantity consumed by current-month candidate consumption.
- For the sample item `Plant = 1200`, `Code mới = 210000316`, removed Pending PO quantity `225` matches current-month tracking quantity `225` for Pending PO plant `1102` and material `210000316`.

### FR-009: Remove Pending PO candidates consumed by remaining current-month deliveries
Description:
- The tool should remove the earliest Pending PO candidates that are expected to be consumed by deliveries still remaining in the current month.

Acceptance Criteria:
- Current Month Tracking Records from the 17th day through the last day of the current month define the remaining current-month quantity by plant and material.
- Pending PO candidates are sorted chronologically before current-month consumption is applied.
- Earliest Pending PO quantities are consumed in order until they cover the remaining current-month tracking quantity.
- A Pending PO may be partially consumed by current-month demand; only the consumed portion is removed and the residual quantity remains available for next-month allocation.
- Reconciliation uses the consumed quantity, not always the full original PO quantity.
- For `Material = 210000311` and Pending PO plant `1102`, two remaining current-month deliveries totaling `200` consume the first two Pending PO candidates dated `4/6/26` and `11/6/26`.

### FR-010: Allocate Pending PO quantities to Planning delivery dates
Description:
- The tool should allocate Pending PO quantities to Planning delivery dates in chronological order.

Acceptance Criteria:
- Pending PO candidates are sorted by `Delivery Date` from oldest to newest before allocation.
- Matching Planning delivery events are parsed as dates and sorted chronologically before allocation.
- Planning delivery quantities are filled from Pending PO quantities in chronological order.
- A single Planning delivery date may be covered by multiple Pending PO rows.
- A single Pending PO row may be split across multiple Planning delivery dates when it exceeds the remaining quantity needed for the current Planning date.
- The allocator must continue using the same Pending PO across later Planning dates until that Pending PO quantity is fully absorbed before advancing to the next Pending PO.
- For the sample `210000305` case, the first `10-Jun` Planning delivery of `1000` is covered by `250 + 625 + 125` from the earliest Pending PO rows, and the remaining `875` of that third PO carries into `17-Jun`.

### FR-011: Produce the monthly delivery tracking workbook
Description:
- The tool should output a Delivery Tracking Workbook for the next month.

Acceptance Criteria:
- The workbook contains the agreed delivery tracking fields in the expected layout once the output schema is defined.
- The output reflects the filtered and enriched records from both sources.
- The target month is represented clearly in the generated result.

## Non-Functional Requirements

### NFR-001: Simplicity
The project should remain simple and easy to maintain.

### NFR-002: Reliability
The tool should fail clearly when input is invalid or required dependencies are unavailable.

### NFR-003: Testability
Core filtering, validation, and merge logic should be testable without depending on SAP or manual Excel operations.
