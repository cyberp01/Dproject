# Product Context

## Background
Sarah (Doan) works in the purchasing department of a food ingredient manufacturing company. One of her recurring monthly tasks is to prepare a workbook that tracks the next month's expected delivery schedule and the quantity of products delivered, mapped to purchase orders in the company system.

## Current Workflow
1. On the 17th day of each month, the Planning department sends the purchasing team a Planning Schedule Workbook for the next month.
2. Sarah filters the Planning Schedule Workbook to keep only the items she manages.
3. Sarah copies the relevant planning data into her personal Delivery Tracking Workbook.
4. Sarah exports pending purchase order data from SAP as a Pending PO Export.
5. Sarah filters the Pending PO Export and manually ports PO-related information into the Delivery Tracking Workbook.
6. The completed Delivery Tracking Workbook becomes the monthly tracking file for expected deliveries and delivered quantities by PO.

## Pain Points
- The same monthly workflow is repeated manually.
- Relevant records must be filtered from multiple Excel sources.
- PO-related enrichment requires manual matching and copying.
- Manual steps create risk of omission, mismatched records, and inconsistent output.

## Desired Workflow
1. Sarah provides the Planning Schedule Workbook for the next month.
2. Sarah provides the Pending PO Export from SAP.
3. The tool filters Planning records to the items managed by Sarah.
4. The tool filters and joins relevant pending PO information.
5. The tool outputs a ready-to-use Delivery Tracking Workbook for the target month.

## Important Constraints
- The workflow is monthly and is triggered by Planning data received on the 17th day of each month.
- The output is prepared for the next delivery month, not the current month.
- The workflow depends on two business inputs: the Planning Schedule Workbook and the Pending PO Export.
- Detailed fields, filter conditions, managed item lists, and matching logic are not defined yet and must be documented before implementation.

## Shared Domain Terminology

- `Planning Schedule Workbook`: the Excel file sent by Planning on the 17th day of each month for the next month's expected deliveries.
- `Pending PO Export`: the SAP export containing pending purchase order data used to enrich the tracking output.
- `Delivery Tracking Workbook`: Sarah's final monthly Excel output used to track delivery schedule and delivered quantity by PO.
- `Delivery Tracking Records`: normalized records created after filtering and merging data from the two inputs.
