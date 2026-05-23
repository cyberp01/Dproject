# Progress

## Current Status
The first all-item transformation pipeline is implemented and can generate next-month tracking records from the current sample inputs. Final-output validation against Sarah's manual baseline is now in place. After disabling PO Blacklist quantity offset and tightening the Current Month Tracking date window to day 17 through month-end, the generated output matches `40 / 53` in-scope items (`75.5%`).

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
- Started an experiment that disables PO Blacklist quantity offset during current-month consumption; blacklisted rows now only exclude POs from next-month candidates
- Rebuilt `04_next_month_tracking_record.csv` after the PO Blacklist quantity-offset experiment; output now has `146` rows
- Re-ran final-output baseline comparison after the experiment; match rate stayed `38 / 53` (`71.7%`)
- Tightened Current Month Tracking Records filtering to the current-month window only: day 17 through the last day of that month
- Rebuilt `04_next_month_tracking_record.csv` after tightening the Current Month Tracking date window; output now has `143` rows
- Re-ran final-output baseline comparison after the date-window fix; match rate improved to `40 / 53` (`75.5%`) with `13 / 53` mismatched items
- Added a package-friendly CLI entrypoint for the Windows `onedir` runtime layout
- Added PyInstaller `onedir` packaging scaffold and Windows build instructions under `packaging/`
- Added CLI smoke tests for missing runtime files and successful packaged runtime layout execution

## In Progress
- Investigate the remaining final-output mismatches, refine the final output schema, and add automated tests
- Investigate the remaining `13 / 53` final-output mismatches after the Current Month Tracking date-window fix
- Build and smoke-test `dist/DProject` on a Windows machine

## Blocked
- The final output schema and broader mismatch-handling policy are not fully defined yet
- The current generated output still mismatches Sarah's manual baseline for `15 / 53` in-scope items

## Next Steps
1. Investigate remaining final-output mismatches from `notebooks/02_compare_manual_baseline.ipynb`
2. Decide whether PO Blacklist quantity offset should remain disabled or be restored with stricter matching rules
3. Confirm whether current-month consumption should also match PO identity, not only plant/material quantity
4. Finalize the Delivery Tracking Workbook output schema
5. Build and smoke-test the Windows `onedir` package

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
- Temporarily disabled PO Blacklist quantity offset as an explicit experiment to retest whether blacklist should affect current-month consumption quantity
- Rebuilt and compared the final output after the experiment; total match rate stayed `71.7%`, with `1200 / 210000006` fixed and `1200 / 210000316` newly mismatched
- Updated the Current Month Tracking Records rule so only delivery dates from day 17 through month-end are treated as remaining current-month deliveries
- Rebuilt and compared after the date-window fix; final-output match rate improved to `40 / 53` (`75.5%`) and mismatch count dropped to `13`
- Prepared the repository for Windows `onedir` packaging with a CLI, PyInstaller spec, PowerShell build script, and runtime layout documentation
- Added and passed the first CLI tests for packaged runtime behavior
