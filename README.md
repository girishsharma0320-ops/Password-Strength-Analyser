
# Password Strength Analyser

## 1. Project Overview

Password Strength Analyser is a Python-based cybersecurity project that evaluates the basic strength of a password.

It checks password length, character types, common passwords, and predictable patterns. It provides a strength score and suggestions for improvement.

## 2. Objectives

- Understand basic password security.
- Identify common and predictable passwords.
- Evaluate password length and character variety.
- Provide useful password improvement suggestions.
- Practise Python programming and automated testing.

## 3. Features

- Password input hidden in the terminal.
- Password length and character-type checks.
- Common password detection.
- Repeated-character detection.
- Simple number, letter, and keyboard sequence detection.
- Weak, Medium, and Strong classifications.
- Score and visual strength meter.
- Suggestions for improving passwords.
- Automated unit tests.

## 4. Technologies Used

- Operating System: Kali Linux
- Programming Language: Python 3
- Editor: GNU Nano
- Testing: Python unittest

## 5. Project Structure

password-strength-analyser/
├── analyser/
│   ├── __init__.py
│   ├── common_passwords.py
│   ├── password_patterns.py
│   ├── strength_checker.py
│   └── suggestions.py
├── data/
│   └── common_passwords.txt
├── tests/
│   └── test_strength.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

## 6. How to Run

1. Open a terminal.
2. Enter the project directory.
3. Activate the project's virtual environment if one is configured.
4. Run:

   python3 main.py

## 7. How to Run Tests

Run:

   python3 -m unittest discover -s tests -v

## 8. Limitations

This project uses simple rules and a small example list of common passwords. Its score is an educational estimate, not a guarantee of security or a prediction of password-cracking time.

It does not currently check passwords against a comprehensive leaked-password database.

## 9. Security and Privacy

Password analysis is performed locally. The project should not save or transmit users' actual passwords.

Use made-up passwords while testing and demonstrating the project.

## 10. Future Improvements

- Improve predictable-pattern detection.
- Expand automated tests.
- Add a more realistic password-strength estimation method.
- Improve the user interface.
- Add safe reporting of analysis results without storing passwords.
