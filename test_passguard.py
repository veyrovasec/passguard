import pytest

from passguard import (
    check_length,
    calculate_base_score,
    calculate_score,
    estimate_entropy,
    find_common_words,
    has_keyboard_sequence,
    has_repeated_characters,
    has_year_pattern,
    find_patterns,
    get_strength,
)


def test_check_length_boundaries():
    assert check_length("abcdefg") == 0
    assert check_length("abcdefgh") == 1
    assert check_length("abcdefghijk") == 1
    assert check_length("abcdefghijkl") == 2


def test_week_one_base_scores_are_preserved():
    assert calculate_base_score("abc123") == 2
    assert calculate_base_score("hello1234") == 3
    assert calculate_base_score("BluePlanet2026!") == 6


def test_estimate_entropy():
    assert estimate_entropy("hello1234") == pytest.approx(46.53, abs=0.01)


def test_empty_password_entropy():
    assert estimate_entropy("") == 0.0


def test_find_common_words():
    assert find_common_words("Password2024!") == ["password"]


def test_no_common_words():
    assert find_common_words("BluePlanet2026!") == []


def test_keyboard_sequence_detected():
    assert has_keyboard_sequence("qwerty") is True
    assert has_keyboard_sequence("321abc") is True


def test_keyboard_sequence_not_detected():
    assert has_keyboard_sequence("BluePlanet") is False


def test_repeated_characters_detected():
    assert has_repeated_characters("Hellooo2026!") is True


def test_repeated_characters_not_detected():
    assert has_repeated_characters("BluePlanet!") is False


def test_year_pattern_detected():
    assert has_year_pattern("Password2024!") is True


def test_year_pattern_not_detected():
    assert has_year_pattern("BluePlanet!") is False


def test_find_multiple_patterns():
    assert find_patterns("Password2024!") == [
        "Common word: password",
        "Year pattern",
    ]


def test_predictable_patterns_reduce_score():
    assert calculate_score("Password2024!") == 4


def test_password_without_patterns_keeps_base_score():
    assert calculate_score("BluePlanet!") == calculate_base_score("BluePlanet!")


def test_strength_categories():
    assert get_strength(2) == "Weak"
    assert get_strength(3) == "Medium"
    assert get_strength(5) == "Strong"
