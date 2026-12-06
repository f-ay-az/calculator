from batch_calculator import process_calculation

def test_multiply():
    assert process_calculation("multiply", "10", "9") == ("OK", 90, "")
