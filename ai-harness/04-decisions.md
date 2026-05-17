# Decision Log

## DD-001: Use a lightweight AI harness for project memory

### Status
Accepted

### Context
The project will be developed with AI assistance and needs durable context across sessions.

### Decision
Use the `ai-harness/` structure defined in `harness_guide.md`.

### Reason
It keeps project goals, requirements, architecture, decisions, progress, tests, and reusable prompts explicit without adding much overhead.

### Alternatives Considered
- Keep notes only in chat history
- Use a larger documentation system from the start

### Consequences
- Positive: Less context loss across sessions
- Negative / trade-off: Small maintenance cost after each meaningful change

## DD-002: Separate core logic from external adapters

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
