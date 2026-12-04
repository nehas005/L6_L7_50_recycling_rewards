# Lab 7: Fuzz Testing

This lab applies property-based testing with Hypothesis to the recycling rewards processor from Lab 6. It adds defensive input validation and fuzz properties for reward calculation, collection acceptance, and pickup slot classification.

## Files

- `processor.py` - fixed application module.
- `test_processor.py` - Hypothesis property tests.
- `requirements.txt` - test dependencies.
- `evidence_checks.py` - deterministic edge-case reproduction and fixed checks.
- `Lab_7_FuzzTesting_Report.pdf` - report with the real console screenshots.
- `processor_output.png`, `evidence_checks.png`, `pytest_output.png` - original console screenshots.

## Run

```sh
python -m pip install -r requirements.txt
python processor.py
python evidence_checks.py
python -m pytest -q test_processor.py
```

The submitted Hypothesis run passed all 6 tests. Invalid inputs are rejected with `ValueError`; valid inputs retain the Lab 6 reward and scheduling behavior.
