# Test Strategy

## Testing Goals
- Verify core business logic
- Catch invalid inputs early
- Prevent regression in important workflows
- Keep test execution reproducible through the project-managed `uv` environment

## Test Types

### Unit Tests
Used for:
- Planning record filtering
- Planning Item Scope matching
- Planning day-column to delivery-event expansion
- Plant Mapping behavior
- Pending PO candidate preparation
- Current-month reconciliation of excluded Pending PO rows
- Current-month consumption of earliest Pending PO candidates
- Chronological quantity allocation from Pending PO candidates into Planning events
- Pending PO validation
- Merge-key behavior
- Domain transformations
- Utility functions

### Integration Tests
Used for:
- End-to-end flow from sample Planning and Pending PO inputs to a generated Delivery Tracking Workbook
- CLI execution against a runtime folder containing `input/`, `config/`, and `output/`
- Excel reader and writer integration
- CLI or adapter invocation if added later

Current coverage:
- CLI missing-file handling
- CLI execution against the packaged runtime folder layout using sample CSV/config files

### Manual Test Harness
Used for:
- Running sample cases quickly
- Debugging real-world edge cases

## Critical Test Cases
- Valid source workbooks should produce the expected Delivery Tracking Records
- Only records within Sarah's Planning Item Scope should appear in output
- Planning records with `Sum <= 0` should be excluded
- Future optional PIC-based inclusion rules should be testable independently from the current scope-list filter
- Positive numeric cells in Planning day columns should become delivery events with the correct date and quantity
- Planning quantities with thousands separators should be parsed without changing their numeric meaning
- Planning plant codes should map to the correct Pending PO plant codes before cross-source matching
- Planning plants without an override mapping should fall back to exact same-plant matching
- Pending PO candidates should sort by delivery date, exclude zero pending quantity, and exclude blacklisted PO numbers
- During the current PO Blacklist experiment, blacklisted PO quantities should not reduce current-month consumption quantity
- Current-month candidate consumption quantities should reconcile against Current Month Tracking Records from day 17 through the last day of the current month for matching plant and material
- Excluded Pending PO rows should preserve a readable removal-rule label
- Remaining current-month tracking quantity should consume earliest Pending PO quantities in chronological order, including partial consumption of the final PO and preservation of its residual quantity
- Pending PO removal rules should respect business priority
- Pending PO quantity allocation should fill Planning dates in chronological order
- A Planning date should support multiple Pending PO allocations when needed
- A Pending PO row should be splittable across multiple Planning dates when it exceeds the remaining requirement of the current date
- The allocator should continue using a partially consumed Pending PO on later Planning dates until that PO is fully absorbed
- Planning day headers such as `1-Jun`, `8-Jun`, and `15-Jun` should be sorted as dates, not lexicographic strings
- Final-output validation should compare the complete output grain: Planning Plant, material, delivery date, PO, PO line, and allocated quantity
- A generated item should only count as matched when its final output rows match Sarah's manual baseline at that complete grain
- Packaged-runtime CLI execution should read default source CSV files from `input/`, config files from `config/`, and write the generated output to `output/`
- Missing packaged-runtime input or config files should produce clear error messages and a non-zero exit code
- Missing required planning fields should fail clearly
- Missing required pending PO fields should fail clearly
- Unmatched records should be handled explicitly
- Ambiguous matches should not silently pass
- The generated output should represent the target month correctly

## Test Execution

- Standard command: `uv run pytest`
- Use `uv run` for Python commands so tests execute inside the project environment defined by `pyproject.toml` and `uv.lock`.
