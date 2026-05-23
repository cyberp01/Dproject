# Implementation Plan

## Phase 1: Workflow Definition
- [x] Define the monthly delivery tracking workflow
- [x] Establish shared domain terminology
- [x] Add initial sample data for exploration
- [x] Define the first Planning filtering rule
- [x] Identify Planning day columns as delivery schedule event sources
- [x] Define the first cross-source plant mappings
- [x] Define the first Pending PO preparation rules
- [x] Define current-month reconciliation for excluded Pending PO rows
- [x] Define current-month consumption of earliest Pending PO candidates
- [x] Define chronological quantity allocation from Pending PO candidates into Planning delivery events
- [x] Define Windows `onedir` packaging approach
- [ ] Document source schemas, output schema, and merge keys

## Phase 2: Core Automation
- [x] Add first core interfaces or functions
- [ ] Implement workbook readers and writer
- [ ] Implement filtering and merge logic
- [x] Implement the first end-to-end automation flow
- [x] Add CLI entrypoint for packaged runtime layout
- [x] Add Windows PyInstaller `onedir` packaging scaffold
- [ ] Add validation for external inputs
- [ ] Add tests for core logic

## Phase 3: Output Hardening
- [ ] Improve error messages
- [ ] Add edge-case handling
- [ ] Refine documentation
- [ ] Add review checklist if the workflow grows
