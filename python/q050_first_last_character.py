"""
Question 50 - Easy
Print the first and last character of a string.

Solution for Python Logic-Building Question Bank
"""


def first_and_last(text):
    """Return (first_char, last_char) using indexing.

    Returns (None, None) for an empty string.
    """
    if not text:
        return None, None
    return text[0], text[-1]


def run_interactive():
    """Ask for a string and print its first and last characters."""
    text = input("Enter a string: ")
    first, last = first_and_last(text)
    if first is None:
        print("The string is empty.")
    else:
        print("First character:", first)
        print("Last character:", last)


if __name__ == "__main__":
    # Non-interactive demo.
    print("First and last character demo")
    for text in ("Python", "a", ""):
        first, last = first_and_last(text)
        print(f"{text!r} -> first={first!r}, last={last!r}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
