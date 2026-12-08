import math
from unittest.mock import patch

import pytest

from passphrase import (
    estimate_passphrase_entropy,
    generate_passphrase,
    load_wordlist,
)


def test_load_wordlist():
    words = load_wordlist()

    assert len(words) == 7776
    assert len(set(words)) == 7776


def test_generate_six_word_passphrase():
    with patch("passphrase.secrets.choice", side_effect=[
        "apple", "river", "cloud", "stone", "forest", "planet"
    ]):
        result = generate_passphrase()

    assert result == "apple-river-cloud-stone-forest-planet"


def test_custom_word_count_and_separator():
    with patch("passphrase.secrets.choice", side_effect=[
        "apple", "river", "cloud", "stone"
    ]):
        result = generate_passphrase(4, ".")

    assert result == "apple.river.cloud.stone"


def test_invalid_word_count():
    with pytest.raises(ValueError):
        generate_passphrase(3)


def test_word_count_above_limit():
    with pytest.raises(ValueError):
        generate_passphrase(11)


def test_boolean_word_count_rejected():
    with pytest.raises(ValueError):
        generate_passphrase(True)


def test_invalid_separator():
    with pytest.raises(ValueError):
        generate_passphrase(6, "")


def test_entropy_calculation():
    expected = 6 * math.log2(7776)

    assert estimate_passphrase_entropy(6) == pytest.approx(expected)


def test_entropy_rejects_invalid_values():
    with pytest.raises(ValueError):
        estimate_passphrase_entropy(0)
