"""
Question 63
Difficulty: Medium
Question: Keep asking for a password until the correct password is entered.
Solution for Python Logic-Building Question Bank
"""

CORRECT_PASSWORD = "python123"


def ask_password_interactive():
    """Repeatedly prompt until the user types the correct password."""
    while True:
        entered = input("Enter password: ")
        if entered == CORRECT_PASSWORD:
            print("Access granted.")
            break
        print("Incorrect password, try again.")


def ask_password_demo(attempts):
    """Non-interactive demo that simulates a sequence of password attempts."""
    for entered in attempts:
        print(f"Attempt: {entered}")
        if entered == CORRECT_PASSWORD:
            print("Access granted.")
            return
        print("Incorrect password, try again.")


if __name__ == "__main__":
    print("--- Demo mode (simulated attempts) ---")
    ask_password_demo(["hello", "admin", CORRECT_PASSWORD])
    print("\n--- Interactive mode ---")
    # comment the next line out if you do not want live input
    ask_password_interactive()
