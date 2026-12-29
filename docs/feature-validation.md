# CSV Validation Feature

## Purpose
Validate synthetic CSV input before release.

## Validation Checks
1. Required columns must exist.
2. Required fields cannot be empty.
3. run_id must be unique.
4. duration_seconds must be a non-negative integer.

## Test Results
- Normal input: PASS
- Empty input: REJECTED
- Negative duration: REJECTED

## Validation Command

python3 scripts/validate.py data/output/working-data.csv
