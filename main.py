import argparse
from getpass import getpass

from src.analyzer import analyze_password


def display_result(result):
    print("\n" + "=" * 45)
    print("PASSWORD ANALYSIS RESULT")
    print("=" * 45)

    print(f"\nScore: {result['score']}/7")
    print(f"Strength: {result['strength']}")

    print("\nSecurity Checks:")

    for check, passed in result["checks"].items():
        status = "PASS" if passed else "FAIL"
        formatted_check = check.replace("_", " ").title()

        print(f"{formatted_check}: {status}")

    if result["suggestions"]:
        print("\nSuggestions:")

        for suggestion in result["suggestions"]:
            print(f"- {suggestion}")
    else:
        print("\nExcellent! Your password meets all security checks.")

    print("\n" + "=" * 45)


def main():
    print("=" * 45)
    parser = argparse.ArgumentParser(
        description="Check a practice password using simple local rules."
    )
    parser.add_argument(
        "--compare",
        action="store_true",
        help="Compare two practice passwords without displaying them.",
    )
    args = parser.parse_args()

    print("PASSWORD STRENGTH ANALYZER")
    print("Use practice passwords you don't use for real accounts.")

    if not args.compare:
        display_result(analyze_password(getpass("Practice password: ")))
        return

    first = analyze_password(getpass("First practice password: "))
    second = analyze_password(getpass("Second practice password: "))
    print(f"\nFirst:  {first['score']}/7 ({first['strength']})")
    print(f"Second: {second['score']}/7 ({second['strength']})")

    for check, passed in first["checks"].items():
        if second["checks"][check] != passed:
            label = check.replace("_", " ").capitalize()
            status = "added" if second["checks"][check] else "lost"
            print(f"- {label}: {status}")

    if first["checks"] == second["checks"]:
        print("Both pass the same character and length checks.")

    if second["suggestions"]:
        print("\nTips for the second password:")
        for suggestion in second["suggestions"]:
            print(f"- {suggestion}")


if __name__ == "__main__":
    main()
