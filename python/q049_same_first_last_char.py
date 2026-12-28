"""
Question 49 - Medium
Check whether a string starts and ends with the same character.

Solution for Python Logic-Building Question Bank
"""


def same_start_end(text):
    """Return True if the first and last characters are the same."""
    # An empty string has no characters, so it returns False.
    if not text:
        return False
    return text[0] == text[-1]


def run_interactive():
    """Ask for a string and report whether it starts and ends the same."""
    text = input("Enter a string: ")
    if same_start_end(text):
        print("The string starts and ends with the same character.")
    else:
        print("The string does NOT start and end with the same character.")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Same start and end demo")
    for text in ("radar", "hello", "abca", "x", ""):
        print(f"{text!r} -> {same_start_end(text)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
