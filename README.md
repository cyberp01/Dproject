# D-project

Small Python automation project for generating Sarah's monthly delivery tracking workbook from Planning schedule data and SAP pending purchase order data.

## Structure

```text
.
├── ai-harness/
├── config/
├── notebooks/
├── sample-data/
├── src/
└── tests/
```

Project behavior, architecture, decisions, and progress are documented in
`ai-harness/`. Start there before implementing new work.

## Python Environment

This project uses `uv` to manage dependencies and the project virtual environment.

```bash
uv sync
uv run pytest
uv run python
```

Use `uv run` for project commands so they execute inside the locked project environment rather than the system Python.

## Memory Updates

When asking an AI assistant to update project memory, use:

```text
update memory
```

The expected workflow is:
1. Inspect `git status --short`
2. Inspect `git diff --stat`
3. Review the relevant diffs and changed files
4. Check what verification actually ran
5. Update only the harness files whose documented truth changed

The reusable prompt lives at `ai-harness/prompts/update-memory.md`.

## Getting Started

1. Read `AGENTS.md`.
2. Read the business workflow in `ai-harness/00-project-brief.md` and
   `ai-harness/01-product-context.md`.
3. Add detailed workbook schemas and transformation rules to the harness.
4. Explore source data in `notebooks/01_data_exploration.ipynb`.
5. Maintain Sarah's Planning item scope in `config/planning_item_scope.csv`.
6. Implement core logic under `src/dproject/`.
7. Add tests under `tests/`.

## Current Output

The current all-item pipeline writes the next-month tracking records to:

```text
sample-data/04_next_month_tracking_record.csv
```

Manual baseline comparison is explored in:

```text
notebooks/02_compare_manual_baseline.ipynb
```
