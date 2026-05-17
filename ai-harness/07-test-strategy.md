# Test Strategy

## Testing Goals
- Verify core business logic
- Catch invalid inputs early
- Prevent regression in important workflows

## Test Types

### Unit Tests
Used for:
- Core transformation logic
- Validation rules
- Utility functions

### Integration Tests
Used for:
- End-to-end flow with sample input and output
- CLI or adapter invocation if added later

### Manual Test Harness
Used for:
- Running sample cases quickly
- Debugging real-world edge cases

## Critical Test Cases
- Valid input should produce expected output
- Missing required input should fail clearly
- Invalid data should return a readable error
- Edge cases should not silently pass
