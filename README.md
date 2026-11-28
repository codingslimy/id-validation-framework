# ID Validation Framework

A Python-based Data Validation Framework that validates record IDs across multiple systems (ALPHA, BETA, GAMMA) via API.

## What it does
- Validates ID format (must start with `ID` and be 6 chars)
- Calls Mock API to get actual status
- Compares Expected vs Actual status
- Generates `validation_report.csv` with PASS/FAIL
- Unit tested with Pytest

## Tech Stack
- Python, Flask, Requests, Pytest, CSV

## How to Run

1. Install dependencies:
```bash
pip install flask pytest requests

2. Start Mock API:
```bash
python mock_api.py

3. In a new terminal, run validator:
```bash
python validator.py

4. Run tests:
```bash
pytest test_validator.py -v


## Sample Output:
ID1001 | ALPHA | PASS | OK
ID1004 | BETA | PASS | OK
Done! Total: 10 | PASS: 10 | FAIL: 0

## Project Structure:
mock_api.py - Fake API simulating 3 systems
validator.py - Main validation logic
test_validator.py - Pytest unit tests
test_data.csv - Input test data
validation_report.csv - Auto-generated report