from validator import check_format

def test_valid_id():
    status, _ = check_format("ID1001")
    assert status == "PASS"

def test_invalid_prefix():
    status, reason = check_format("XX1001")
    assert status == "FAIL"
    assert reason == "FORMAT_MISMATCH"

def test_invalid_length():
    status, _ = check_format("ID100")
    assert status == "FAIL"