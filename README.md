# Repository Workflow Project

## 1. Project Overview

This project demonstrates a simulated DevOps repository workflow.
It validates synthetic CSV data using Python.

## 2. Input Files

- practice-data.csv: Original practice dataset (24 records).
- data-dictionary.csv: Field definitions.
- mock-input.json: Synthetic JSON input (24 records).
- validation-template.csv: Test case template.

## 3. Working Files

- working-data.csv: Working copy of original CSV.
- working-input.json: Working copy of JSON input.

Original input files are preserved.

## 4. Validation Assumptions

1. All five required fields must be present.
2. Required field values cannot be empty.
3. run_id must be unique.
4. duration_seconds must be a non-negative integer.

These are project assumptions, not official source constraints.

## 5. Validation Results

| Test | Expected Result | Observed Result |
|---|---|---|
| T01 Normal | Accept 24 records | PASS |
| T02 Empty | Reject empty input | PASS |
| T03 Negative duration | Reject negative duration | PASS |

Evidence is stored in the evidence directory.

## 6. Tools Used

- Google Cloud Shell
- Git
- Python 3
- CSV and JSON

## 7. Limitations

This is a synthetic practice project.
No production systems or real customer data were used.
Local Git protection does not provide server-side branch protection.

## 8. Reproducibility

Run the validation using:

python3 scripts/validate.py data/output/working-data.csv
