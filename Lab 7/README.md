# Lab 7: Fuzz Testing

This lab applies property-based testing with Hypothesis to the recycling rewards processor from Lab 6. It adds a defensive input-validation layer and fuzz properties for reward calculation, collection acceptance, and pickup slot classification.

## Files

- `processor.py` - fixed application module.
- `test_processor.py` - Hypothesis properties for valid and malformed values.
- `requirements.txt` - test dependencies.
- `Lab_7_FuzzTesting_Report.pdf` - run evidence and findings.

## Run

```sh
python -m pip install -r requirements.txt
python processor.py
python -m pytest -q test_processor.py
```

Invalid values raise `ValueError`; valid values retain the Lab 6 reward and scheduling behavior.

## Validation note

The accompanying report distinguishes the local deterministic validation from the Hypothesis pytest suite. Hypothesis and pytest were unavailable in the report-generation environment, so install the listed dependencies to execute the property suite.
