"""
Question 52 - Medium
Check whether a word is a palindrome using indexing or slicing.

Solution for Python Logic-Building Question Bank
"""


def is_palindrome(word):
    """Return True if the word reads the same forwards and backwards.

    Comparison ignores letter case.
    """
    cleaned = word.lower()
    return cleaned == cleaned[::-1]


def run_interactive():
    """Ask for a word and report whether it is a palindrome."""
    word = input("Enter a word: ")
    if is_palindrome(word):
        print(f"{word!r} is a palindrome.")
    else:
        print(f"{word!r} is not a palindrome.")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Palindrome demo")
    for word in ("radar", "Level", "python", "madam"):
        print(f"{word!r} -> {is_palindrome(word)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
