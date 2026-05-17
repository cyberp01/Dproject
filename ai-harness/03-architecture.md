# Architecture

## Overview
The project will use a small layered structure: pure core logic in the package, external adapters added only when the first workflow requires them.

## Main Components

### Core Logic
Responsibility:
- Transform validated inputs into outputs
- Hold business rules
- Remain independent from files, network, CLI, and other adapters

### Adapters
Responsibility:
- Read external inputs
- Write outputs
- Call external systems when required by the workflow

### Validation
Responsibility:
- Reject malformed external inputs early
- Produce clear error messages

## Data Flow

```text
Input
  -> Adapter / Reader
  -> Validation
  -> Core Logic
  -> Adapter / Writer
  -> Output
```

## Folder Structure

```text
project-root/
├── src/
│   └── dproject/
├── tests/
└── ai-harness/
```

## Dependency Rules

- Core logic must not depend on adapters.
- I/O code must not contain domain transformation logic.
- Validation should happen at system boundaries.
- Core logic should be independently testable.
