# PassGuard

A command-line password strength checker written in Python.

## Legal and ethical note
Scanning or attacking systems you do not own, or do not have written permission to test, is illegal.
This project only runs on your own machine. Test it with sample passwords only, never real ones.

## Run
    python -m venv venv
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # Linux / macOS
    python passguard.py

The checker needs no external libraries. Tests need pytest.
On Windows, input is masked with * using msvcrt; other systems use getpass.

## Scoring
- Length: 8-11 characters = 1 point, 12 or more = 2 points
- Lowercase, uppercase, digit, symbol: 1 point each
- Weak: under 8 characters or score 3 or less. Medium: score 4. Strong: 5 or 6.

- Patterns remove points: common word -2; sequence, repeated characters or year -1 each

## Week 2 features
- Entropy estimate: length * log2(pool size)
- Common passwords and words loaded from common.txt
- Brute-force time estimate

## Test
    pip install pytest
    pytest -v

## Limitation
Entropy and brute-force time assume random characters. common.txt is a small sample list.