# PassGuard

PassGuard is a Python password assessment and secure passphrase generation project.

It evaluates password length, character variety, estimated entropy, predictable patterns, and whether a password appears in the Have I Been Pwned (HIBP) Pwned Passwords database.

PassGuard also includes a Streamlit web interface and a passphrase generator using Python's cryptographically secure `secrets` module.

## Features

### Password assessment
- Checks password length and character variety.
- Estimates theoretical character entropy in bits.
- Detects common dictionary words using `common.txt`.
- Detects keyboard sequences.
- Detects three or more consecutive repeated characters.
- Detects year patterns.
- Applies penalties for predictable patterns.
- Provides improvement suggestions.
- Hides password input in the command-line interface.

### Breach checking
- Uses the HIBP Pwned Passwords range API.
- Calculates the SHA-1 hash locally.
- Sends only the first five hash characters to HIBP.
- Compares the remaining hash suffix locally.
- Uses response padding and request timeouts.
- Handles network and HTTP errors.
- Reports unavailable results separately from passwords not found.

The full password and full hash are never sent to HIBP.

### Secure passphrase generation
- Generates passphrases using `secrets.choice`.
- Uses the EFF large wordlist containing 7,776 unique words.
- Supports configurable passphrase lengths from 4 to 10 words.
- Supports configurable word separators.
- Estimates word-selection entropy.
- Assesses generated phrases using the existing PassGuard checks.
- Runs generated phrases through the HIBP breach check.

The wordlist is stored in `eff_large_wordlist.txt` alongside the Python files.

Wordlist source:
https://www.eff.org/files/2016/07/18/eff_large_wordlist.txt

### Streamlit web interface
- Provides a password assessment page.
- Provides a passphrase generator.
- Displays strength, entropy, breach results, and predictable patterns.
- Explains how PassGuard handles password data.
- Uses a password-type input for entered passwords.

## Scoring

The character-variety score has a maximum of 6 points.

Week 1 introduced a score based on password length and character variety.

Week 2 added penalties for predictable pattern categories. The final score cannot fall below zero.

Strength categories:
- 0–2: Weak
- 3–4: Medium
- 5–6: Strong

The character-variety score is a heuristic. It is not the same as passphrase word-selection entropy.

## Entropy estimates

### Character entropy

PassGuard estimates theoretical character entropy using:

`entropy = length × log2(pool_size)`

This assumes randomly and independently selected characters. Human-created passwords may be more predictable than the estimate suggests.

### Passphrase entropy

For generated passphrases, PassGuard uses:

`entropy = word_count × log2(wordlist_size)`

The EFF wordlist contains 7,776 unique entries.

For example:
- 4 words: approximately 51.70 bits.
- 6 words: approximately 77.55 bits.

This estimate assumes that each word is selected independently and uniformly from the complete wordlist.

The separator does not add entropy.

## Privacy and SHA-1

PassGuard does not intentionally write entered passwords or generated passphrases to files or application logs.

Values are processed temporarily in application memory. The Streamlit form clears the entered password after submission.

For breach checking:
1. The password is hashed locally using SHA-1.
2. Only the first five hexadecimal hash characters are sent to HIBP.
3. The remaining hash suffix is compared locally.

SHA-1 is used only for compatibility with the HIBP range API. It is not used for password storage.

When running PassGuard locally, processing takes place on the local machine. When hosted remotely, the server running the application receives submitted values for processing.

Do not enter real account passwords into demonstrations or untrusted deployments.

## Requirements

- Python 3
- Dependencies listed in `requirements.txt`
- `eff_large_wordlist.txt` in the project directory
- Internet connection for live breach checking

Install dependencies:

`python -m pip install -r requirements.txt`

## Run the command-line application

`python passguard.py`

## Run the web application

`streamlit run app.py`

Open the local address shown in the terminal, usually:

`http://localhost:8501`

## Run tests

`python -m pytest -q`

The tests include mocked API responses, so they do not require an internet connection.

## Limitations

PassGuard uses simple local rules and a small common-word list. Its character-variety score is a heuristic, not a complete measure of password security.

A password or passphrase not found in the HIBP database is not necessarily safe.

Entropy figures are theoretical estimates based on their stated assumptions.

This is an educational project, not a guarantee of password security.

Only test passwords that you own or have permission to assess.
