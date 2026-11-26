
from getpass import getpass

from analyser.strength_checker import analyse_password
from analyser.suggestions import get_suggestions


def display_meter(score):
    total = 6
    filled = round((score / total) * 12)
    return "[" + "#" * filled + "." * (12 - filled) + "]"


def main():
    print("=" * 40)
    print("       PASSWORD STRENGTH ANALYSER")
    print("=" * 40)

    password = getpass("Enter a test password: ")

    if not password:
        print("\nError: Password cannot be empty.")
        return

    result = analyse_password(password)

    print("\n--- PASSWORD ANALYSIS ---")
    print("Strength:", result["strength"])
    print("Score:", result["score"], "/ 6")
    print("Strength meter:", display_meter(result["score"]))

    suggestions = get_suggestions(result["feedback"])

    print("\nSuggestions to improve your password:")

    for suggestion in suggestions:
        print("*", suggestion)

    print("\nAnalysis complete.")


if __name__ == "__main__":
    main()
