import string
import getpass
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
def calculate_score(pw):
    score = (
        check_length(pw)
        + int(has_lowercase(pw))
        + int(has_uppercase(pw))
        + int(has_digit(pw))
        + int(has_symbol(pw))
    )
    return score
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

    return tips
def main():
    pw = getpass.getpass("Enter a sample password: ")

    score = calculate_score(pw)
    strength = get_strength(score)
    tips = get_tips(pw)

    print(f"\nScore: {score}/6")
    print(f"Strength: {strength}")

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print(f"- {tip}")
    else:
        print("\nNo missing character rules!")


if __name__ == "__main__":
    main()
