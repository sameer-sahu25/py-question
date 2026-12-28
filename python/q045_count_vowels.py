"""
Question 45 - Easy
Count vowels in a string.

Solution for Python Logic-Building Question Bank
"""


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in the text."""
    vowels = "aeiou"
    return sum(1 for ch in text.lower() if ch in vowels)


def run_interactive():
    """Ask for a string and print its vowel count."""
    text = input("Enter a string: ")
    print("Number of vowels:", count_vowels(text))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Count vowels demo")
    for text in ("hello", "AEIOU", "rhythm", "Python Programming"):
        print(f"{text!r} -> {count_vowels(text)} vowels")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
