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
    print("PASSWORD STRENGTH ANALYZER")
    print("=" * 45)

    password = input("\nEnter a password to analyze: ")

    result = analyze_password(password)

    display_result(result)


if __name__ == "__main__":
    main()