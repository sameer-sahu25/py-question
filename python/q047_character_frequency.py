"""
Question 47 - Medium
Count the frequency of a chosen character in a string.

Solution for Python Logic-Building Question Bank
"""


def char_frequency(text, target):
    """Return how many times the chosen character appears in the text."""
    return text.count(target)


def run_interactive():
    """Ask for a string and a character, then print the frequency."""
    text = input("Enter a string: ")
    target = input("Enter the character to count: ")
    print(f"The character {target!r} appears {char_frequency(text, target)} time(s).")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Character frequency demo")
    print("'banana', 'a' ->", char_frequency("banana", "a"))
    print("'mississippi', 's' ->", char_frequency("mississippi", "s"))
    print("'hello', 'z' ->", char_frequency("hello", "z"))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
