
# Validation Results – Task 1

## Project: Delivery Pipeline (Simulated)

The Python validation script was tested using three cases.

| Test ID | Test Case | Expected Result | Observed Result | Test Outcome | Evidence |
|---|---|---|---|---|---|
| TC-01 | Normal input | Accept valid CSV data | VALIDATION PASSED | PASS | normal-test.png |
| TC-02 | Missing status | Reject input and report missing status | VALIDATION FAILED – Missing status | PASS | missing-status-test.png |
| TC-03 | Invalid status | Reject input and report invalid status | VALIDATION FAILED – Invalid status | PASS | invalid-status-test.png |

## Validation Summary

- Total test cases: 3
- Passed test cases: 3
- Failed test cases: 0

## Validation Rules Tested

1. All required fields must contain values.
2. Status must be one of: pending, open, closed.
3. Valid input must pass validation.
4. Invalid input must be rejected with an appropriate error.

## Tools Used

- Python
- CSV module
- Visual Studio Code
- Git

## Note

The missing-status and invalid-status CSV files are synthetic test inputs created for this assignment. The original supplied dataset was kept unchanged.
