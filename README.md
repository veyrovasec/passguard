# PassGuard

PassGuard is a Python command-line password assessment tool.

It evaluates password length, character variety, estimated entropy, predictable patterns, and whether a password appears in the Have I Been Pwned (HIBP) Pwned Passwords database.

## Features

### Password assessment
- Checks password length and character variety.
- Estimates theoretical entropy in bits.
- Detects common dictionary words using `common.txt`.
- Detects keyboard sequences.
- Detects three or more consecutive repeated characters.
- Detects year patterns.
- Applies penalties for predictable patterns.
- Provides improvement suggestions.
- Hides password input using `getpass`.

### Breach checking
- Uses the HIBP Pwned Passwords range API.
- Calculates the SHA-1 hash locally.
- Sends only the first five hash characters to HIBP.
- Compares the remaining hash suffix locally.
- Uses response padding and request timeouts.
- Handles network and HTTP errors.

The full password and full hash are never sent to HIBP.

## Scoring

The Week 1 score uses password length and character variety, with a maximum of 6 points.

Week 2 adds a one-point penalty for each detected pattern category. The final score cannot fall below zero.

Strength categories:
- 0–2: Weak
- 3–4: Medium
- 5–6: Strong

The breach result is displayed separately from the strength score.

## Entropy estimate

PassGuard estimates entropy using:

`entropy = length × log2(pool_size)`

This is a theoretical estimate that assumes randomly and independently selected characters. Human-created passwords may be more predictable than the estimate suggests.

## Privacy and SHA-1

SHA-1 is used only for compatibility with the HIBP range API. The password is hashed locally, and only its first five hexadecimal hash characters are sent to HIBP.

SHA-1 is not used for password storage.

## Requirements

- Python 3
- Dependencies in `requirements.txt`

Install dependencies with `python -m pip install -r requirements.txt`.

## Run

Run the application with `python passguard.py`.

An internet connection is required for the live breach check. If the service is unavailable, PassGuard reports an unavailable result rather than claiming the password was not found.

## Run tests

Run `python -m pytest -q`.

The tests use mocked API responses and do not require internet access.

## Limitations

PassGuard uses simple local rules and a small common-word list. A password not found in the HIBP database is not necessarily safe.

This is an educational project, not a guarantee of password security.

Only test passwords that you own or have permission to assess.
