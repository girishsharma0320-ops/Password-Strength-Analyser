import string
from analyser.common_passwords import COMMON_PASSWORDS
from analyser.password_patterns import detect_patterns


def analyse_password(password):
    score = 0
    feedback = []

    common_passwords = {
        item.casefold() for item in COMMON_PASSWORDS
    }

    if password.casefold() in common_passwords:
        return {
            "score": 0,
            "strength": "Weak",
            "feedback": [
                "This is a common password. Choose a unique one."
            ]
        }

    # Check password length
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append(
            "Use a longer password, preferably 15+ characters."
        )

    # Check character types
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Consider adding lowercase letters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Consider adding uppercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Consider adding numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Consider adding special symbols.")

    # Detect predictable patterns
    patterns = detect_patterns(password)

    if patterns:
        score = max(0, score - 2)
        feedback.extend(patterns)

    # Keep the score within 0 to 6
    score = min(score, 6)

    # Determine strength
    if len(password) < 8 or score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback
    }
