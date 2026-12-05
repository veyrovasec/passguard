
# PassGuard

PassGuard is a Python command-line password strength checker.

It evaluates password length, character variety, estimated entropy, and
predictable patterns to provide a more informative strength assessment.

## Features

- Checks password length and character variety.
- Estimates theoretical entropy in bits.
- Detects common dictionary words using `common.txt`.
- Detects keyboard sequences.
- Detects three or more consecutive repeated characters.
- Detects year patterns such as 2024.
- Reduces the final score when predictable patterns are found.
- Provides suggestions for improving password choices.
- Uses `getpass` to hide password input.

## Scoring

The original Week 1 score is calculated from length and character variety,
with a maximum of 6 points.

Week 2 adds a one-point penalty for each detected pattern category.
The final score cannot fall below zero.

Strength categories:

- 0–2: Weak
- 3–4: Medium
- 5–6: Strong

## Entropy estimate

PassGuard estimates entropy using:

`entropy = length × log2(pool_size)`

The character pool is estimated from the character types present:
lowercase letters, uppercase letters, digits, and symbols.

This is a theoretical estimate that assumes characters are selected
randomly and independently. Human-created passwords may be much more
predictable than this estimate suggests.

## Requirements

- Python 3
- pytest (for running tests)

## Run

```bash
python passguard.py
```

## Run tests

```bash
python -m pytest -q
```

## Limitations

PassGuard uses simple local rules and a small common-word list.
It is an educational project, not a guarantee of password security.
It does not connect to external services or verify passwords against
real-world breach databases.

Only test passwords that you own or have permission to assess.
