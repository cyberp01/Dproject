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
- Pending PO validation
- Merge-key behavior
- Domain transformations
- Utility functions

### Integration Tests
Used for:
- End-to-end flow from sample Planning and Pending PO inputs to a generated Delivery Tracking Workbook
- Excel reader and writer integration
- CLI or adapter invocation if added later

### Manual Test Harness
Used for:
- Running sample cases quickly
- Debugging real-world edge cases

## Critical Test Cases
- Valid source workbooks should produce the expected Delivery Tracking Records
- Only records within Sarah's managed-item scope should appear in output
- Missing required planning fields should fail clearly
- Missing required pending PO fields should fail clearly
- Unmatched records should be handled explicitly
- Ambiguous matches should not silently pass
- The generated output should represent the target month correctly

## Test Execution

- Standard command: `uv run pytest`
- Use `uv run` for Python commands so tests execute inside the project environment defined by `pyproject.toml` and `uv.lock`.
