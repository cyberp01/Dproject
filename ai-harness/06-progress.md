# Progress

## Current Status
Project planning has started. The monthly delivery tracking workflow is defined at a business level, but detailed schemas and transformation rules are still pending.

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

## In Progress
- Explore source data and define source fields, output fields, Sarah's item filters, and record matching logic

## Blocked
- Detailed source schemas and business rules have not been provided yet

## Next Steps
1. Document the Planning Schedule Workbook fields and sample rows
2. Document the Pending PO Export fields and sample rows
3. Define Sarah's managed-item filter and merge keys
4. Finalize the Delivery Tracking Workbook schema
5. Implement the smallest end-to-end automation path

## Last Session Summary
- Initialized the repository structure and AI harness according to `harness_guide.md`
- Added a more complete Python-focused `.gitignore`
- Captured the real monthly delivery tracking workflow and standardized the domain terminology
- Added the first data exploration notebook for the three sample CSV files
- Standardized project execution around `uv run`
- Defined how future AI assistants should update harness memory from actual repository changes
