# Known Issues

## KI-001: Detailed workbook schemas and merge rules are not yet defined

### Problem
The business workflow and first Planning filter are known, but detailed source fields, output fields, and Pending PO record matching rules have not been specified yet.

### Impact
Implementation cannot progress responsibly beyond high-level design.

### Current Workaround
Use shared domain terminology, inspect raw sample files in the notebook, and keep architecture at the workflow level.

### Proposed Fix
Document source schemas, sample rows, Pending PO merge keys, output schema, and handling for unmatched records.

### Status
Open

## KI-002: Future PIC-based inclusion rule is not active yet

### Problem
The workflow may later need to include Planning records where `PIC == "ĐOAN"`, but Sarah is still in probation and those records are not available yet.

### Impact
The current active filter uses only the maintained Planning Item Scope plus `Sum > 0`.

### Current Workaround
Keep the active rule based on `Plant`, `Code mới`, and `Sum > 0`, while keeping the filter design composable.

### Proposed Fix
Add the optional `PIC == "ĐOAN"` inclusion rule when the business data becomes available and confirm the intended precedence against the maintained scope list.

### Status
Deferred

## KI-003: Planning and Pending PO plant codes require maintained mapping

### Problem
Planning and Pending PO data use different plant codes for equivalent business locations. For example, the current known mappings include `1200 -> 1102` and `2100 -> 2101`.

### Impact
The Pending PO merge rule cannot use a direct `Planning.Plant == PendingPO.Plant` join.

### Current Workaround
Use the maintained Plant Mapping as an override before comparing cross-source records.

### Proposed Fix
Keep `config/plant_mapping.csv` current as business mappings change or expand. Remove obsolete override rows when source systems become aligned.

### Status
Known Constraint

## KI-004: Current Month Tracking Records reconciliation scope is only partially specified

### Problem
Current Month Tracking Records are now used to reconcile excluded Pending PO quantities for the remaining current-month period, but the full reconciliation scope and failure handling are not yet defined.

### Impact
The sample reconciliation is understood, but broader behavior for mismatches, partial matches, and ambiguous cases still needs definition.

### Current Workaround
Use the sample reconciliation to validate the concept during exploration. The active date window is day 17 through the last day of the current month.

### Proposed Fix
Define mismatch handling, matching keys, and whether reconciliation is only diagnostic or should block output generation.

### Status
Open

## KI-005: Final output still mismatches the manual baseline for some in-scope items

### Problem
The current generated next-month tracking output does not yet match Sarah's manual baseline for every item when compared at the final output grain of Planning Plant, material, delivery date, PO, PO line, and allocated quantity.

### Impact
The current all-item pipeline is not ready to be treated as production-equivalent output.

### Current Workaround
Use `notebooks/02_compare_manual_baseline.ipynb` to compare the generated output with `02b_pending_po.csv` and inspect the `15 / 53` mismatched items.

### Proposed Fix
Investigate the remaining mismatched items, identify missing allocation or business rules, then convert confirmed cases into automated regression tests.

### Status
Open

## KI-006: PO Blacklist quantity handling is under experiment

### Problem
It is unclear whether blacklisted PO quantities should offset current-month tracking quantity before current-month candidate consumption. The earlier implementation did apply this offset, but the current experiment disables it.

### Impact
Final-output matching may improve or regress depending on whether the offset was accidentally masking or causing allocation errors.

### Current Workaround
Treat blacklisted POs as exclusions only. Do not subtract their quantities from current-month tracking quantity during the current experiment.

### Proposed Fix
Compare the generated output before and after the experiment against Sarah's manual baseline. If the previous behavior is needed, restore the documented rollback logic from `DD-006` and add regression tests.

### Status
Experimental
