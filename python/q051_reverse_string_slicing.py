"""
Question 51 - Easy
Reverse a string using slicing.

Solution for Python Logic-Building Question Bank
"""


def reverse_string(text):
    """Return the reversed string using slice notation."""
    return text[::-1]


def run_interactive():
    """Ask for a string and print its reverse."""
    text = input("Enter a string: ")
    print("Reversed:", reverse_string(text))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Reverse string demo")
    for text in ("Python", "12345", "a"):
        print(f"{text!r} -> {reverse_string(text)!r}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
