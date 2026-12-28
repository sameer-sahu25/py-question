"""
Question 54 - Medium
Find the middle character(s) of a string, handling even and odd lengths.

Solution for Python Logic-Building Question Bank
"""


def middle_characters(text):
    """Return the middle character for odd length, or the middle two for even.

    Returns an empty string for an empty string.
    """
    length = len(text)
    if length == 0:
        return ""
    middle = length // 2
    if length % 2 == 1:
        # Odd length: single middle character.
        return text[middle]
    # Even length: the two central characters.
    return text[middle - 1: middle + 1]


def run_interactive():
    """Ask for a string and print its middle character(s)."""
    text = input("Enter a string: ")
    print("Middle character(s):", middle_characters(text))


if __name__ == "__main__":
    # Non-interactive demo covering odd, even and empty lengths.
    print("Middle character demo")
    for text in ("python", "abcde", "abcd", ""):
        print(f"{text!r} -> {middle_characters(text)!r}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
