# AGENTS.md

Before making changes, read:

1. `ai-harness/00-project-brief.md`
2. `ai-harness/01-product-context.md`
3. `ai-harness/02-requirements.md`
4. `ai-harness/03-architecture.md`
5. `ai-harness/04-decisions.md`
6. `ai-harness/06-progress.md`
7. `ai-harness/instructions.xml`

Working rules:
- Keep the project small and maintainable.
- Use the shared domain terminology defined in the harness.
- Separate core logic from Excel I/O, SAP exports, and other adapters.
- Use the project-managed `uv` environment for Python work.
- Run Python commands through `uv run`, including tests such as `uv run pytest`.
- Add or update tests for changed behavior.
- Update `ai-harness/06-progress.md` after meaningful work.
- Update `ai-harness/04-decisions.md` when making a new technical or product decision.
- When asked to update memory, review `git status --short`, `git diff --stat`, relevant diffs, changed files, and actual verification results before editing harness documents.

Development workflow:
- Product and technical decisions belong in `ai-harness/04-decisions.md`.
- AI working rules belong in `AGENTS.md`, `ai-harness/instructions.xml`, and reusable prompts.
- Use `ai-harness/prompts/update-memory.md` when refreshing project memory after a work session.
