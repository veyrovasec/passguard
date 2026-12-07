import getpass
import hashlib
import math
import re
import string
from pathlib import Path

import requests


HIBP_RANGE_URL = "https://api.pwnedpasswords.com/range/"
HIBP_TIMEOUT = 10


def check_length(pw):
    if len(pw) < 8:
        return 0
    elif len(pw) < 12:
        return 1
    else:
        return 2


def has_lowercase(pw):
    return any(c.islower() for c in pw)


def has_uppercase(pw):
    return any(c.isupper() for c in pw)


def has_digit(pw):
    return any(c.isdigit() for c in pw)


def has_symbol(pw):
    return any(c in string.punctuation for c in pw)


# Week 1 scoring rules, preserved as the base score.
def calculate_base_score(pw):
    score = (
        check_length(pw)
        + int(has_lowercase(pw))
        + int(has_uppercase(pw))
        + int(has_digit(pw))
        + int(has_symbol(pw))
    )
    return score


def estimate_entropy(pw):
    pool_size = 0

    if has_lowercase(pw):
        pool_size += 26

    if has_uppercase(pw):
        pool_size += 26

    if has_digit(pw):
        pool_size += 10

    if has_symbol(pw):
        pool_size += len(string.punctuation)

    if pool_size == 0:
        return 0.0

    return len(pw) * math.log2(pool_size)


def find_common_words(pw):
    common_file = Path(__file__).with_name("common.txt")

    with common_file.open("r", encoding="utf-8") as file:
        common_words = [
            line.strip().lower()
            for line in file
            if line.strip()
        ]

    pw_lower = pw.lower()

    return [
        word for word in common_words
        if word in pw_lower
    ]


def has_keyboard_sequence(pw):
    keyboard_rows = (
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm",
        "1234567890",
    )

    pw_lower = pw.lower()

    for row in keyboard_rows:
        for i in range(len(row) - 2):
            sequence = row[i:i + 3]

            if sequence in pw_lower or sequence[::-1] in pw_lower:
                return True

    return False


def has_repeated_characters(pw):
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True

    return False


def has_year_pattern(pw):
    return re.search(r"(?:19|20)\d{2}", pw) is not None


def find_patterns(pw):
    patterns = []

    common_words = find_common_words(pw)
    if common_words:
        patterns.append(
            "Common word: " + ", ".join(common_words)
        )

    if has_keyboard_sequence(pw):
        patterns.append("Keyboard sequence")

    if has_repeated_characters(pw):
        patterns.append("Repeated characters")

    if has_year_pattern(pw):
        patterns.append("Year pattern")

    return patterns


def check_breach(pw):
    password_hash = hashlib.sha1(
        pw.encode("utf-8"),
        usedforsecurity=False,
    ).hexdigest().upper()

    prefix = password_hash[:5]
    suffix = password_hash[5:]

    try:
        response = requests.get(
            HIBP_RANGE_URL + prefix,
            headers={
                "Add-Padding": "true",
                "User-Agent": "PassGuard/1.0",
            },
            timeout=HIBP_TIMEOUT,
        )
        response.raise_for_status()

    except requests.RequestException:
        return None

    for line in response.text.splitlines():
        parts = line.strip().split(":")

        if len(parts) != 2:
            continue

        returned_suffix, count_text = parts

        if returned_suffix.upper() == suffix:
            try:
                return int(count_text)
            except ValueError:
                return None

    return 0


# Each detected pattern category deducts one point.
def calculate_score(pw):
    base_score = calculate_base_score(pw)
    pattern_penalty = len(find_patterns(pw))

    return max(0, base_score - pattern_penalty)


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def get_tips(pw):
    tips = []

    if len(pw) < 8:
        tips.append("Use at least 8 characters.")
    elif len(pw) < 12:
        tips.append("Consider using 12 or more characters.")

    if not has_uppercase(pw):
        tips.append("Add at least one uppercase letter.")

    if not has_lowercase(pw):
        tips.append("Add at least one lowercase letter.")

    if not has_digit(pw):
        tips.append("Add at least one number.")

    if not has_symbol(pw):
        tips.append("Add at least one symbol.")

    patterns = find_patterns(pw)

    for pattern in patterns:
        if pattern.startswith("Common word"):
            tips.append("Avoid common dictionary words.")
        elif pattern == "Keyboard sequence":
            tips.append("Avoid predictable keyboard sequences.")
        elif pattern == "Repeated characters":
            tips.append("Avoid repeating the same character.")
        elif pattern == "Year pattern":
            tips.append("Avoid predictable year patterns.")

    return tips


def main():
    pw = getpass.getpass("Enter a sample password: ")

    score = calculate_score(pw)
    strength = get_strength(score)
    entropy = estimate_entropy(pw)
    patterns = find_patterns(pw)
    tips = get_tips(pw)
    breach_count = check_breach(pw)

    print(f"\nScore: {score}/6")
    print(f"Strength: {strength}")
    print(f"Estimated entropy: {entropy:.2f} bits")

    print("\nBreach check:")
    if breach_count is None:
        print("Unavailable: could not connect to the breach-check service.")
    elif breach_count > 0:
        print(f"Found in known breaches: {breach_count:,} occurrences.")
    else:
        print("No match found in the Pwned Passwords data.")

    if patterns:
        print("\nPredictable patterns detected:")
        for pattern in patterns:
            print(f"- {pattern}")
    else:
        print("\nNo predictable patterns detected.")

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print(f"- {tip}")
    else:
        print("\nNo improvement suggestions.")


if __name__ == "__main__":
    main()
