"""PassGuard: a simple password strength checker."""
import getpass
import math
import re
import string
from pathlib import Path

COMMON_FILE = Path(__file__).with_name("common.txt")
SEQUENCES = ("qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890",
             "abcdefghijklmnopqrstuvwxyz")


def load_common():
    """Read common passwords and words from common.txt."""
    text = COMMON_FILE.read_text(encoding="utf-8")
    return {line.strip().lower() for line in text.splitlines() if line.strip()}


COMMON = load_common()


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


def entropy_bits(pw):
    """Estimate entropy as length * log2(pool size)."""
    sets = (string.ascii_lowercase, string.ascii_uppercase,
            string.digits, string.punctuation + " ")
    pool = sum(len(chars) for chars in sets if any(c in chars for c in pw))
    if any(c not in "".join(sets) for c in pw):
        pool += 100  # rough allowance for other characters
    return len(pw) * math.log2(pool) if pool else 0.0


def has_common_word(pw):
    lower = pw.lower()
    return lower in COMMON or any(len(w) >= 4 and w in lower for w in COMMON)


def has_sequence(pw, run=4):
    lower = pw.lower()
    for seq in SEQUENCES:
        for line in (seq, seq[::-1]):
            if any(line[i:i + run] in lower for i in range(len(line) - run + 1)):
                return True
    return False


def has_repeats(pw):
    return re.search(r"(.)\1\1", pw) is not None


def has_year(pw):
    return re.search(r"19\d\d|20\d\d", pw) is not None


# (check, points removed, message)
PATTERNS = [
    (has_common_word, 2, "Avoid common words and passwords"),
    (has_sequence, 1, "Avoid sequences like qwerty or 1234"),
    (has_repeats, 1, "Avoid repeated characters like aaa"),
    (has_year, 1, "Avoid years like 2004"),
]


def base_score(pw):
    """Week 1 score and tips."""
    score = check_length(pw)
    tips = []
    if len(pw) < 12:
        tips.append("Use at least 12 characters")
    for rule, tip in RULES:
        if rule(pw):
            score += 1
        else:
            tips.append(tip)
    return score, tips


def get_rating(pw, score, clean):
    if len(pw) < 8 or score <= 3:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    # Long passphrases with no patterns get at least Medium
    if clean and len(pw) >= 16 and len(set(pw)) >= 5 and rating == "Weak":
        rating = "Medium"

    # Common passwords are always Weak
    if pw.lower() in COMMON:
        rating = "Weak"
    return rating


def evaluate(pw):
    """Return (score out of 6, rating, list of tips)."""
    score, tips = base_score(pw)
    found = [(points, tip) for check, points, tip in PATTERNS if check(pw)]
    score = max(0, score - sum(points for points, _ in found))
    tips += [tip for _, tip in found]
    return score, get_rating(pw, score, not found), tips


def crack_time(bits, guesses_per_second=1e10):
    """Average brute-force time in plain English."""
    if bits > 100:
        return "more than a trillion years"
    seconds = 2 ** bits / 2 / guesses_per_second
    for name, size in (("years", 31_536_000), ("days", 86_400),
                       ("hours", 3600), ("minutes", 60), ("seconds", 1)):
        if seconds >= size:
            return f"about {seconds / size:,.0f} {name}"
    return "less than a second"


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
    bits = entropy_bits(pw)
    print(f"Entropy: {bits:.1f} bits (estimate)")
    print(f"Brute-force time: {crack_time(bits)} at 10 billion guesses/sec")
    if any(check(pw) for check, _, _ in PATTERNS):
        print("Warning: patterns make it much faster to guess than this")
    for tip in tips:
        print(f" - {tip}")


if __name__ == "__main__":
    main()