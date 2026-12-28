"""
Question 101 (Medium): Count the frequency of each character in a string using a dictionary.
Solution for Python Logic-Building Question Bank
"""


def char_frequency(text):
    """Return a dictionary mapping each character to its frequency."""
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency


if __name__ == "__main__":
    text = "hello world"
    print(f"Text: {text!r}")
    print("\nCharacter frequency:")
    for char, count in char_frequency(text).items():
        print(f"  {char!r}: {count}")
