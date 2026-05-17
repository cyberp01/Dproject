# Architecture

## Overview
The project will use a small layered structure: pure transformation logic in the package, with Excel-specific readers and writers kept as adapters around that core.

## Main Components

### Core Logic
Responsibility:
- Transform validated Planning and Pending PO data into Delivery Tracking Records
- Hold filtering and merge rules
- Remain independent from Excel files, SAP exports, CLI, and other adapters

### Adapters
Responsibility:
- Read the Planning Schedule Workbook
- Read the Pending PO Export
- Write the Delivery Tracking Workbook
- Call external systems only if later requirements explicitly add that behavior

### Validation
Responsibility:
- Reject malformed source workbooks early
- Produce clear error messages

### Domain Models
Responsibility:
- Represent normalized planning rows, pending PO rows, and delivery tracking records
- Provide stable internal shapes even if source workbook layouts evolve

## Data Flow

```text
Planning Schedule Workbook
  -> Planning Reader
  -> Validation
  -> Normalized Planning Records

Pending PO Export
  -> Pending PO Reader
  -> Validation
  -> Normalized Pending PO Records

Normalized Records
  -> Core Filtering + Merge Logic
  -> Delivery Tracking Records
  -> Delivery Tracking Writer
  -> Delivery Tracking Workbook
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
- Excel I/O code must not contain domain transformation logic.
- Validation should happen at system boundaries.
- Core logic should be independently testable.
