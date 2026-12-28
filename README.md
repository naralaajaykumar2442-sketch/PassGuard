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

No external libraries are needed.
On Windows, input is masked with * using msvcrt; other systems use getpass.

## Scoring
- Length: 8-11 characters = 1 point, 12 or more = 2 points
- Lowercase, uppercase, digit, symbol: 1 point each
- Weak: under 8 characters or score 3 or less. Medium: score 4. Strong: 5 or 6.

## Limitation
It checks length and character types only. It does not detect common or leaked passwords,
so something like `Password123!` still rates as Strong.

## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4014)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4014
