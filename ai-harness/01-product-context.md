# Product Context

## Background
This project is being initialized before the exact automation use case is finalized. The current goal is to establish a lightweight structure that supports fast iteration with AI while preserving project memory.

## Current Workflow
1. A repetitive task is handled manually.
2. The exact inputs, outputs, and failure cases still need to be documented.
3. Changes are not yet tracked in a durable project memory.

## Pain Points
- Manual work is repetitive and error-prone.
- Requirements can drift if they are not written down early.
- AI-assisted development becomes less reliable without shared context.

## Desired Workflow
1. Define one concrete automation flow.
2. Capture expected behavior and acceptance criteria.
3. Implement the smallest end-to-end solution.
4. Add tests and update project memory after each session.

## Important Constraints
- Keep the project small and easy to change.
- Prefer the standard library unless a dependency has a clear payoff.
- Keep business logic independent from CLI, files, network services, and other adapters.
