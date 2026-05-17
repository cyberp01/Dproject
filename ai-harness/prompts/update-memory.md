# Update AI Harness Memory Prompt

Please update the AI harness based on the latest work.

## Required Review Before Updating

First, inspect the current repository state:

1. Run `git status --short`
2. Review `git diff --stat`
3. Review the relevant `git diff` contents
4. Check newly added or changed files that are not fully represented in the diff summary
5. Note the latest tests or verification commands that were actually run

Use the repository changes as the source of truth. Do not rely only on the conversation history.

Update only files that need changes:

- `ai-harness/04-decisions.md` only if a new product or technical decision about the tool was made.
- `ai-harness/06-progress.md` with current status.
- `ai-harness/07-test-strategy.md` if testing approach changed.
- `ai-harness/08-known-issues.md` if new issues or limitations were discovered.
- Any other harness file only if the repo changes prove that its documented truth is now outdated.

## Update Rules

- Summarize what changed, what is now done, what is still in progress, and what is blocked.
- Record only work that is supported by actual file changes, command output, or explicit user-provided decisions.
- Preserve unresolved unknowns instead of filling gaps with assumptions.
- Keep `06-progress.md` concise and current rather than append-only.
- If implementation changed the product behavior, check whether requirements or architecture also need updates.
- Do not add AI workflow rules or repository maintenance rules to `04-decisions.md`; those belong in `AGENTS.md`, `instructions.xml`, or reusable prompts.
- If no harness file needs changes, say so explicitly.

Keep updates concise and factual.
Do not invent progress that did not happen.
