import csv
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:5000/validate"

def check_format(record_id):
    # Rule 1: Must start with ID and be 6 chars
    if not record_id.startswith("ID"):
        return "FAIL", "FORMAT_MISMATCH"
    if len(record_id) != 6:
        return "FAIL", "FORMAT_MISMATCH"
    return "PASS", "OK"

def validate_record(record_id, system, expected):
    # Step 1: Check format first
    status, reason = check_format(record_id)
    if status == "FAIL":
        return status, reason
    
    # Step 2: Call Mock API
    try:
        response = requests.get(f"{API_URL}/{record_id}")
        actual_status = response.json().get("status")
    except:
        return "FAIL", "API_NOT_REACHABLE"

    # Step 3: Compare expected vs actual
    if actual_status == expected:
        return "PASS", "OK"
    else:
        return "FAIL", f"EXPECTED_{expected}_GOT_{actual_status}"

# Main execution
results = []
with open('test_data.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        record_id = row['record_id']
        system = row['system']
        expected = row['expected_status']
        status, reason = validate_record(record_id, system, expected)
        results.append({
            'record_id': record_id,
            'system': system,
            'expected': expected,
            'result': status,
            'reason': reason,
            'checked_at': datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        print(f"{record_id} | {system} | {status} | {reason}")

# Save report
with open('validation_report.csv', 'w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=['record_id','system','expected','result','reason','checked_at'])
    writer.writeheader()
    writer.writerows(results)

total = len(results)
passed = sum(1 for r in results if r['result'] == 'PASS')
failed = total - passed
print(f"\nDone! Total: {total} | PASS: {passed} | FAIL: {failed}")