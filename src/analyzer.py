import re


COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "abc123",
    "admin",
    "welcome",
    "letmein",
}


def has_sequential_pattern(password):
    """
    Detect common sequential number or alphabetical patterns.
    """

    password_lower = password.lower()

    sequential_patterns = [
        "0123456789",
        "9876543210",
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
    ]

    for sequence in sequential_patterns:
        for length in range(4, len(sequence) + 1):
            for start in range(len(sequence) - length + 1):
                pattern = sequence[start:start + length]

                if pattern in password_lower:
                    return True

    return False



def analyze_password(password):
    """
    Analyze a password and return its score, strength,
    detected features, and improvement suggestions.
    """

    score = 0
    suggestions = []
    checks = {}

    # Empty password
    if not password:
        return {
            "score": 0,
            "strength": "Very Weak",
            "checks": {
                "length": False,
                "uppercase": False,
                "lowercase": False,
                "numbers": False,
                "special_characters": False,
            },
            "suggestions": ["Password cannot be empty."],
        }

    # Check password length
    if len(password) >= 12:
        score += 3
        checks["length"] = True
    elif len(password) >= 8:
        score += 2
        checks["length"] = True
        suggestions.append(
            "Use at least 12 characters for a stronger password."
        )
    else:
        score += 1
        checks["length"] = False
        suggestions.append(
            "Increase the password length to at least 8 characters."
        )

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
        checks["uppercase"] = True
    else:
        checks["uppercase"] = False
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
        checks["lowercase"] = True
    else:
        checks["lowercase"] = False
        suggestions.append("Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"\d", password):
        score += 1
        checks["numbers"] = True
    else:
        checks["numbers"] = False
        suggestions.append("Add at least one number.")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
        checks["special_characters"] = True
    else:
        checks["special_characters"] = False
        suggestions.append("Add at least one special character.")

    # Check common passwords
    if password.lower() in COMMON_PASSWORDS:
        score = max(0, score - 3)
        suggestions.append(
            "Avoid using common or easily guessable passwords."
        )

    # Check repeated characters
    if re.search(r"(.)\1\1", password):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid repeating the same character multiple times."
        )
        
    # Check sequential patterns
    if has_sequential_pattern(password):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid predictable sequential patterns such as 1234 or abcd."
        )

    # Determine strength
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    elif score <= 7:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "score": score,
        "strength": strength,
        "checks": checks,
        "suggestions": suggestions,
    }