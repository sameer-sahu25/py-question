"""
Question 139 (Easy)
Check whether a character exists in a string.
Solution for Python Logic-Building Question Bank
"""


def check_character(text, character):
    """Return True if the character exists in the string."""
    return character in text


if __name__ == "__main__":
    # Non-interactive demo
    text = "Programming"
    for char in ("g", "z", "m", "P"):
        found = check_character(text, char)
        print(f"{char!r} in {text!r}? {found}")
