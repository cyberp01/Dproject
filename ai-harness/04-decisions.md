# Decision Log

## DD-001: Separate core logic from external adapters

### Status
Accepted

### Context
Automation tools often grow from one script into workflows that touch files, APIs, or other services.

### Decision
Business logic must stay separate from CLI, files, network services, and other adapters.

### Reason
This keeps the project easy to test and easier to extend later.

### Alternatives Considered
- Start with a single script containing all behavior

### Consequences
- Positive: Better testability and clearer boundaries
- Negative / trade-off: Slightly more structure up front

## DD-002: Use explicit domain terminology for source and output workbooks

### Status
Accepted

### Context
The initial description used generic names such as "Final Output Excel", which are easy to misunderstand during future AI-assisted development.

### Decision
Use the following shared names in documentation and code discussions:
- `Planning Schedule Workbook`
- `Pending PO Export`
- `Delivery Tracking Workbook`
- `Delivery Tracking Records`

### Reason
These names describe each artifact by business role, making discussions clearer for both humans and AI coding assistants.

### Alternatives Considered
- Keep generic names such as "Planning file" and "Final Output Excel"
- Use names tied directly to the current manual spreadsheet names

### Consequences
- Positive: Clearer communication and more stable domain language
- Negative / trade-off: Existing informal names may still appear in conversation and need to be mapped back to the shared terminology
