"""
Question 41 - Medium
Validate a password using length, digit and uppercase requirements.

Solution for Python Logic-Building Question Bank
"""


def validate_password(password):
    """Return (is_valid, list_of_failed_rules).

    Rules: at least 8 characters, at least one digit,
    and at least one uppercase letter.
    """
    problems = []
    if len(password) < 8:
        problems.append("must be at least 8 characters long")
    if not any(ch.isdigit() for ch in password):
        problems.append("must contain at least one digit")
    if not any(ch.isupper() for ch in password):
        problems.append("must contain at least one uppercase letter")
    return (len(problems) == 0, problems)


def run_interactive():
    """Ask for a password and report whether it is valid."""
    password = input("Enter a password: ")
    valid, problems = validate_password(password)
    if valid:
        print("Password is valid.")
    else:
        print("Password is invalid:")
        for problem in problems:
            print(" -", problem)


if __name__ == "__main__":
    # Non-interactive demo with valid and invalid passwords.
    print("Password validation demo")
    for password in ("abc", "abcdefgh", "abcdefg1", "Abcdefg1", "PASSWORD1"):
        valid, problems = validate_password(password)
        print(f"{password!r} -> valid={valid} problems={problems}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
