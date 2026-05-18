# Progress

## Current Status
The first all-item transformation pipeline is implemented and can generate next-month tracking records from the current sample inputs. Final-output validation against Sarah's manual baseline is now in place, and the current generated output matches `38 / 53` in-scope items (`71.7%`).

## Done
- Created project scaffold for a small Python automation tool
- Added the full AI harness structure
- Added baseline Python packaging files
- Expanded `.gitignore` with common Python development artifacts
- Defined the monthly delivery tracking business workflow
- Established shared names for the main input and output artifacts
- Added sample CSV files and an initial data exploration notebook
- Set up the project-managed Python environment with `uv`
- Added `pandas`, `pytest`, and `ipykernel` to project dependencies
- Added a repository-evidence-based memory update workflow for future AI sessions
- Added Sarah's maintained Planning Item Scope initialized from `PIC == HUY`
- Explored Planning filtering by `Plant`, `Code mới`, and `Sum > 0`
- Recorded future support for optional `PIC == "ĐOAN"` inclusion once business data becomes available
- Identified the Planning day columns after `Sum` as the source of planned delivery date and quantity events
- Began Pending PO exploration with sample Planning item `Plant = 1200`, `Code mới = 210000316`
- Added maintained Plant Mapping entries for `1200 -> 1102` and `2100 -> 2101`
- Added a maintained PO Blacklist initialized with `4100002140`
- Defined initial Pending PO preparation rules for sorting, zero-quantity removal, blacklist exclusion, and current-month quantity consumption
- Renamed the third sample input to Current Month Tracking Records and captured its future reference role
- Used Current Month Tracking Records to reconcile Pending PO rows excluded from next-month candidate preparation
- Added the first sample assignment of Planning delivery dates onto Pending PO candidates
- Replaced positional date assignment with chronological quantity allocation into Planning delivery events
- Defined how remaining current-month tracking quantities consume earliest Pending PO candidates before next-month assignment
- Reordered Pending PO removal rules by business priority and made current-month date removal conditional
- Refined current-month consumption to support partial PO usage and carry residual quantity into next-month allocation
- Implemented the first reusable all-item pipeline and generated `04_next_month_tracking_record.csv`
- Added a manual-baseline comparison notebook using `02b_pending_po.csv`
- Simplified baseline validation to one final-output comparison at the grain of Planning Plant, material, delivery date, PO, PO line, and allocated quantity
- Measured the current final-output comparison result at `38 / 53` matched items and `15 / 53` mismatched items

## In Progress
- Investigate the remaining final-output mismatches, refine the final output schema, and add automated tests

## Blocked
- The final output schema and broader mismatch-handling policy are not fully defined yet
- The current generated output still mismatches Sarah's manual baseline for `15 / 53` in-scope items

## Next Steps
1. Investigate the `15` current final-output mismatches from `notebooks/02_compare_manual_baseline.ipynb`
2. Review `04_next_month_tracking_record.csv` across the mismatched sample materials
3. Finalize the Delivery Tracking Workbook output schema
4. Define broader mismatch-handling policy for allocation and reconciliation
5. Add automated tests for the confirmed sample cases

## Last Session Summary
- Initialized the repository structure and AI harness according to `harness_guide.md`
- Added a more complete Python-focused `.gitignore`
- Captured the real monthly delivery tracking workflow and standardized the domain terminology
- Added the first data exploration notebook for the three sample CSV files
- Standardized project execution around `uv run`
- Defined how future AI assistants should update harness memory from actual repository changes
- Defined the first Planning filter and created the maintained Planning Item Scope input
- Documented that day-level Planning cells, not only `Sum`, drive the delivery schedule
- Started Pending PO filtering exploration and found that exact `Plant + Material` matching does not work for the first sample item
- Captured the first cross-source Plant Mapping needed for Pending PO matching
- Captured the first Pending PO preparation rules and the maintained PO Blacklist
- Confirmed the sample reconciliation where excluded Pending PO quantity `225` matches current-month tracking quantity `225`
- Added `Plan Delivery Date` to sample Pending PO candidates using matching Planning events
- Confirmed that Planning dates must be filled by quantity allocation rather than one-row-to-one-date matching
- Added current-month consumption logic for the HC2 sample case
- Generated the first all-item next-month tracking record CSV from the implemented pipeline
- Added a manual-baseline notebook and reduced validation to one final-output comparison that includes PO and PO line assignment
- Measured the first full comparison result: `38 / 53` items match, `15 / 53` items mismatch
