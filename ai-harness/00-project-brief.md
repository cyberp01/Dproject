# Project Brief

## Project Name
D-project

## Purpose
Build a small Python automation tool that helps Sarah (Doan), a purchasing employee, prepare the monthly delivery tracking workbook for the next month.

## Target Users
- Sarah (Doan), a purchasing employee who performs the monthly tracking task

## Core Problem
Every month, Sarah manually combines delivery schedule data from Planning with pending purchase order data exported from SAP in order to prepare a personal workbook used to track expected deliveries and delivered quantities by PO. The process is repetitive and requires filtering and merging data from multiple sources.

## Success Criteria
- Given a Planning Schedule Workbook and a Pending PO Export, the tool can produce a Delivery Tracking Workbook for the target month.
- The tool preserves the business rules for selecting Sarah's managed items and enriching them with PO information.
- Failures are explicit and understandable when source data is missing, malformed, or cannot be matched.

## Scope
In scope:
- Monthly preparation of the Delivery Tracking Workbook for the next month
- Reading the Planning Schedule Workbook
- Reading the Pending PO Export from SAP
- Filtering records relevant to Sarah
- Enriching Planning data with PO information
- Producing an Excel-based Delivery Tracking Workbook

Out of scope:
- Automating SAP login or SAP export unless explicitly added later
- Replacing company planning systems or procurement systems
- Broad platform features beyond this monthly delivery tracking workflow
- Unnecessary abstractions or enterprise-scale infrastructure
