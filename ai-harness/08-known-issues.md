# Known Issues

## KI-001: Detailed workbook schemas and transformation rules are not yet defined

### Problem
The business workflow is known, but detailed source fields, output fields, Sarah's item filters, and record matching rules have not been specified yet.

### Impact
Implementation cannot progress responsibly beyond high-level design.

### Current Workaround
Use shared domain terminology, inspect raw sample files in the notebook, and keep architecture at the workflow level.

### Proposed Fix
Document source schemas, sample rows, filter conditions, merge keys, output schema, and handling for unmatched records.

### Status
Open
