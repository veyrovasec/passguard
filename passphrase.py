import math
import secrets
from pathlib import Path


WORDLIST_PATH = Path(__file__).with_name("eff_large_wordlist.txt")


def load_wordlist(path=WORDLIST_PATH):
    words = []

    with Path(path).open("r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()

            if len(parts) == 2 and parts[0].isdigit():
                words.append(parts[1])

    if len(words) != 7776 or len(set(words)) != 7776:
        raise ValueError("The EFF wordlist is missing or invalid.")

    return words


def generate_passphrase(word_count=6, separator="-", wordlist=None):
    if not isinstance(word_count, int) or isinstance(word_count, bool):
        raise ValueError("Word count must be an integer.")

    if not 4 <= word_count <= 10:
        raise ValueError("Choose between 4 and 10 words.")

    if not isinstance(separator, str) or not 1 <= len(separator) <= 5:
        raise ValueError("Separator must contain 1 to 5 characters.")

    words = wordlist if wordlist is not None else load_wordlist()

    if not words:
        raise ValueError("Wordlist cannot be empty.")

    selected_words = [
        secrets.choice(words)
        for _ in range(word_count)
    ]

    return separator.join(selected_words)


def estimate_passphrase_entropy(word_count, wordlist_size=7776):
    if word_count <= 0 or wordlist_size <= 1:
        raise ValueError("Word count and wordlist size must be positive.")

    return word_count * math.log2(wordlist_size)
