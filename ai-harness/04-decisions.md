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

## DD-003: Use a maintained cross-source plant mapping

### Status
Accepted

### Context
Planning and Pending PO data use different plant codes for the same business locations because the underlying business flow is not fully normalized and involves movement across multiple factories.

### Decision
Maintain an explicit Plant Mapping as an override table between Planning plant codes and Pending PO plant codes. The initial mappings are:
- `1200 -> 1102`
- `2100 -> 2101`

If a Planning plant is not present in the mapping table, matching falls back to the original Planning plant code.

### Reason
This prevents the merge logic from relying on a false direct equality assumption between source systems.

### Alternatives Considered
- Join the two sources directly on plant code
- Ignore plant when matching records

### Consequences
- Positive: Cross-source matching reflects the actual business process
- Positive: Future mapping changes can be maintained as data instead of code edits
- Positive: Obsolete mappings can be removed later without changing code when source systems become aligned
- Negative / trade-off: The mapping file becomes another business input that must be kept current while overrides are needed

## DD-004: Use a maintained PO blacklist for exceptional exclusions

### Status
Accepted

### Context
Some Pending PO rows may need to be excluded because of edge cases that are known to Sarah but are not captured by the standard date or quantity rules.

### Decision
Maintain a `PO Blacklist` as data rather than hard-coding exceptional purchase orders in the transformation logic. The initial blacklist contains PO `4100002140`.

### Reason
This lets Sarah update exceptional exclusions without requiring code changes.

### Alternatives Considered
- Hard-code special-case PO exclusions in the filter logic
- Ignore edge-case exclusions until they appear in output

### Consequences
- Positive: Exceptional business handling remains visible and maintainable
- Positive: The standard Pending PO filter logic stays simpler
- Negative / trade-off: The blacklist must be reviewed and maintained as business exceptions change

## DD-005: Apply active Pending PO removal rules by business priority

### Status
Accepted

### Context
Different Pending PO removal rules can target overlapping rows. Applying them in the wrong order can produce incorrect candidate sets for next-month assignment.

### Decision
Apply the active Pending PO removal rules in this order:
1. `REMOVE_ZERO_PENDING_QTY`
2. `REMOVE_BLACKLISTED_PO`
3. `REMOVE_PO_COVERED_BY_CURRENT_MONTH_TRACKING`

### Reason
The active workflow should rely on explicit current-month tracking consumption rather than a separate date-window-only rule.

### Alternatives Considered
- Apply current-month date filtering before blacklist and consumption
- Apply all rules independently without priority

### Consequences
- Positive: Candidate selection follows the business process more closely
- Positive: Each removed row has a clearer explanation
- Negative / trade-off: The pipeline must preserve staged rule execution rather than a single combined boolean filter

## DD-006: Temporarily disable PO Blacklist quantity offset during current-month consumption

### Status
Experimental

### Context
The pipeline previously subtracted the `Still to be delivered` quantity of blacklisted PO rows from the current-month tracking quantity before consuming remaining Pending PO candidates. This behavior was introduced during reconciliation work, but it is not clearly established as a business rule and can create residual quantities that are hard to explain.

### Decision
For the current experiment, PO Blacklist rows only exclude matching purchase orders from next-month candidates. Their quantities are not subtracted from the current-month tracking quantity before `REMOVE_PO_COVERED_BY_CURRENT_MONTH_TRACKING` consumption runs.

### Reason
This isolates the business meaning of the PO Blacklist as an exceptional exclusion list and allows the team to retest final-output matching without the additional blacklist quantity offset.

### Rollback Note
If testing shows the offset behavior is needed, restore the previous logic by subtracting the sum of blacklisted rows' `Still to be delivered (qty) parsed` from `remaining_current_month_quantity` before current-month candidate consumption.

### Consequences
- Positive: PO Blacklist behavior is easier to reason about during mismatch investigation
- Positive: Future AI assistants can identify this as a reversible experiment rather than a settled business decision
- Negative / trade-off: Some cases that depended on blacklist quantity offset may regress until the correct reconciliation rule is defined

## DD-007: Package the tool for Windows with PyInstaller onedir

### Status
Accepted

### Context
Sarah should be able to run the tool on Windows without installing Python, uv, or project dependencies.

### Decision
Prepare the project for a PyInstaller `--onedir` Windows package. The packaged runtime folder contains `DProject.exe`, PyInstaller internals, `config/`, `input/`, and `output/`.

### Reason
`--onedir` is easier to troubleshoot than `--onefile`, supports external config files cleanly, and avoids requiring end users to install anything.

### Alternatives Considered
- Require users to run the project through Python and uv
- Build a single-file executable with PyInstaller `--onefile`
- Build a GUI before the business logic and output contract are stable

### Consequences
- Positive: End users only need the built `dist/DProject` folder
- Positive: Config files remain visible and maintainable
- Positive: The CLI can be tested before building the executable
- Negative / trade-off: The Windows executable should be built on Windows, not from macOS
