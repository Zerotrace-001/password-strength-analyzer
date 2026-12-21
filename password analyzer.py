import re
from getpass import getpass

# Small sample; swap in a larger common-password list later
COMMON = {"password", "123456", "123456789", "qwerty", "admin",
          "letmein", "welcome", "iloveyou", "password123"}


def analyze(password):
    """Return (rating, tips) for a password."""
    if password.lower() in COMMON:
        return "Very weak", ["This is a very common password. Pick another."]

    score, tips = 0, []

    # Length counts the most
    if len(password) >= 16:
        score += 4
    elif len(password) >= 12:
        score += 3
    elif len(password) >= 8:
        score += 1
        tips.append("Make it at least 12 characters.")
    else:
        tips.append("Too short. Use at least 12 characters.")

    # Character variety
    kinds = [r"[a-z]", r"[A-Z]", r"\d", r"[^A-Za-z0-9]"]
    variety = sum(bool(re.search(k, password)) for k in kinds)
    score += variety - 1
    if variety < 3:
        tips.append("Mix upper and lower case, numbers and symbols.")

    # Predictable patterns
    if re.search(r"(.)\1\1", password):
        score -= 1
        tips.append("Avoid repeated characters like 'aaa'.")
    if re.search(r"123|abc|qwe|password", password, re.IGNORECASE):
        score -= 2
        tips.append("Avoid sequences and obvious words.")

    if len(password) < 8 or score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"
    return rating, tips


if __name__ == "__main__":
    rating, tips = analyze(getpass("Enter a password (hidden): "))
    print(f"Strength: {rating}")
    for tip in tips:
        print(f"- {tip}")