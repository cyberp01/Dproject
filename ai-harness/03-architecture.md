# Architecture

## Overview
The project will use a small layered structure: pure transformation logic in the package, with Excel-specific readers and writers kept as adapters around that core.

## Main Components

### Core Logic
Responsibility:
- Transform validated Planning and Pending PO data into Delivery Tracking Records
- Hold filtering and merge rules, including Planning Item Scope matching and future optional Planning criteria
- Expand day-level Planning schedule cells into delivery events
- Remain independent from Excel files, SAP exports, CLI, and other adapters

### Adapters
Responsibility:
- Read the Planning Schedule Workbook
- Read the Pending PO Export
- Write the Delivery Tracking Workbook
- Call external systems only if later requirements explicitly add that behavior

### CLI and Packaged Runtime
Responsibility:
- Provide a command-line entrypoint for development and packaged execution
- Support a Windows PyInstaller `--onedir` runtime folder
- Read default input files from `input/`, config files from `config/`, and write output files to `output/`
- Allow explicit path overrides for development and troubleshooting

### Validation
Responsibility:
- Reject malformed source workbooks early
- Produce clear error messages

### Domain Models
Responsibility:
- Represent normalized planning rows, pending PO rows, and delivery tracking records
- Provide stable internal shapes even if source workbook layouts evolve
- Represent cross-source plant mappings explicitly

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

Current Month Tracking Records
  -> Current Month Tracking Reader
  -> Validation
  -> Normalized Current Month Tracking Records

PO Blacklist
  -> Blacklist Reader
  -> Validation

Planning Item Scope
  -> Scope Reader
  -> Validation

Plant Mapping
  -> Mapping Reader
  -> Validation

Normalized Records + Planning Item Scope + Plant Mapping + PO Blacklist
  -> Core Filtering
  -> Planning Delivery Event Expansion
  -> Pending PO Candidate Preparation
  -> Current Month Reconciliation
  -> Current Month Candidate Consumption
  -> Plan Quantity Allocation
  -> Merge Logic
  -> Delivery Tracking Records
  -> Delivery Tracking Writer
  -> Delivery Tracking Workbook
```

## Folder Structure

```text
project-root/
├── src/
│   └── dproject/
├── packaging/
├── tests/
└── ai-harness/
```

## Dependency Rules

- Core logic must not depend on adapters.
- Excel I/O code must not contain domain transformation logic.
- Validation should happen at system boundaries.
- Core logic should be independently testable.
- Planning filtering should remain composable so future criteria such as `PIC == "ĐOAN"` can be added without rewriting the workflow.
- Planning day columns should be normalized into explicit delivery events before downstream matching logic depends on them.
- Cross-source plant matching should resolve through the maintained Plant Mapping first and fall back to exact same-plant matching when no override exists.
- Pending PO preparation should apply deterministic filters before merge matching.
- Pending PO removal rules should preserve their defined priority because later rules operate on the candidate set left by earlier rules.
- Pending PO rows excluded for current-month handling should be reconcilable against Current Month Tracking Records before they are ignored for next-month planning.
- Remaining current-month tracking quantity should consume earliest Pending PO quantities before next-month plan dates are assigned, including partial consumption of the final PO when needed.
- Pending PO quantities should be allocated chronologically into Planning delivery events before final output assembly.
- Allocation must support many-to-one and one-to-many relationships between Pending PO rows and Planning delivery dates.
- Allocation should fully absorb the current Pending PO before advancing to the next Pending PO.
- Packaged runtime logic should resolve paths relative to the executable folder when frozen, and relative to the current working directory during normal CLI execution.
