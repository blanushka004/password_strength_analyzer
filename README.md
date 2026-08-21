# Password Strength Analyzer

A Python-based password security analyzer that evaluates password strength using multiple security criteria and provides recommendations for creating stronger passwords.

## Features

- Password length analysis
- Uppercase and lowercase character detection
- Number detection
- Special character detection
- Common password detection
- Repeated character detection
- Sequential pattern detection
- Password strength scoring
- Security improvement suggestions
- Unit testing with Python `unittest`

## Strength Levels

| Score | Strength |
|------:|----------|
| 0–2 | Very Weak |
| 3–4 | Weak |
| 5–6 | Medium |
| 7 | Strong |

## Project Structure

```text
password_strength_analyzer/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   └── analyzer.py
└── tests/
    ├── __init__.py
    └── test_analyzer.py
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/blanushka004/password_strength_analyzer.git
cd password_strength_analyzer
```

Run the analyzer:

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover tests
```

All 5 tests currently pass.

## Technologies

- Python
- Regular Expressions (`re`)
- Unit Testing (`unittest`)
- Git & GitHub

## Example

```text
Enter a password to analyze: MySecure@Password123

Score: 7/7
Strength: Strong

Security Checks:
Length: PASS
Uppercase: PASS
Lowercase: PASS
Numbers: PASS
Special Characters: PASS
```

## Future Improvements

- Password entropy calculation
- Keyboard pattern detection
- Graphical user interface
- More advanced password security analysis
- Expanded test coverage