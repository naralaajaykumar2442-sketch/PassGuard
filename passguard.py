"""PassGuard: a simple password strength checker."""
import getpass
import string

COMMON = {"password", "password1", "password1!", "password@123",
          "welcome@123", "admin@123", "qwerty123", "12345678"}


def check_length(pw):
    """0 points under 8 characters, 1 for 8-11, 2 for 12 or more."""
    if len(pw) >= 12:
        return 2
    if len(pw) >= 8:
        return 1
    return 0


def has_lower(pw):
    return any(c.islower() for c in pw)


def has_upper(pw):
    return any(c.isupper() for c in pw)


def has_digit(pw):
    return any(c.isdigit() for c in pw)


def has_symbol(pw):
    return any(c in string.punctuation for c in pw)


RULES = [
    (has_lower, "Add at least one lowercase letter"),
    (has_upper, "Add at least one uppercase letter"),
    (has_digit, "Add at least one digit"),
    (has_symbol, "Add at least one symbol"),
]


def evaluate(pw):
    """Return (score out of 6, rating, list of tips)."""
    score = check_length(pw)
    tips = []
    if len(pw) < 12:
        tips.append("Use at least 12 characters")
    for rule, tip in RULES:
        if rule(pw):
            score += 1
        else:
            tips.append(tip)

    if len(pw) < 8 or score <= 3:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    # Long passphrases get at least Medium, unless very repetitive
    if len(pw) >= 16 and len(set(pw)) >= 5 and rating == "Weak":
        rating = "Medium"

    # Common passwords are always Weak
    if pw.lower() in COMMON:
        rating = "Weak"
        tips.insert(0, "This is a very common password, choose another")

    return score, rating, tips


def read_password(prompt):
    """Show * for each typed character (Windows); hide input elsewhere."""
    try:
        import msvcrt
    except ImportError:
        return getpass.getpass(prompt)

    print(prompt, end="", flush=True)
    chars = []
    while True:
        c = msvcrt.getwch()
        if c in ("\r", "\n"):          # Enter
            print()
            return "".join(chars)
        if c == "\x03":                 # Ctrl+C
            raise KeyboardInterrupt
        if c == "\b":                   # Backspace
            if chars:
                chars.pop()
                print("\b \b", end="", flush=True)
        elif c in ("\x00", "\xe0"):     # arrow and function keys
            msvcrt.getwch()
        else:
            chars.append(c)
            print("*", end="", flush=True)


def main():
    pw = read_password("Enter a sample password: ")
    score, rating, tips = evaluate(pw)
    print(f"Score: {score}/6")
    print(f"Strength: {rating}")
    for tip in tips:
        print(f" - {tip}")


if __name__ == "__main__":
    main()