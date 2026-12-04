# PassGuard

A Python command-line password strength checker.

## Features

- Checks password length.
- Detects lowercase and uppercase letters.
- Detects digits and symbols.
- Calculates a strength score.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions for missing rules.
- Hides password input using Python's getpass module.

## Scoring

The maximum score is 6.

- Length below 8 characters: 0 points
- Length of 8–11 characters: 1 point
- Length of 12 or more characters: 2 points
- Lowercase letter: 1 point
- Uppercase letter: 1 point
- Digit: 1 point
- Symbol: 1 point

### Strength levels

- 0–2: Weak
- 3–4: Medium
- 5–6: Strong

This is an educational scoring system, not a guarantee of password security.

## Requirements

- Python 3.14 or compatible Python 3 version.
- No external Python packages required.

## How to run

Clone the repository:

    git clone https://github.com/veyrovasec/passguard.git

Enter the project directory:

    cd passguard

Run the program:

    python passguard.py

## Ethical and Legal Use

Scanning or attacking systems you do not own or
have written permission to test is illegal.

PassGuard runs locally on your own machine.
Use only invented sample passwords during development
and demonstrations.

Never enter real passwords into demonstration software.
