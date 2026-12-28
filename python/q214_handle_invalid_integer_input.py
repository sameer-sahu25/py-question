"""
Question 214 - Easy
Q: Handle invalid integer input using ValueError.
Solution for Python Logic-Building Question Bank
"""

def parse_int(text):
    """Convert text to int, raising/returning a message on invalid input."""
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' is not a valid integer.")
        return None


def interactive():
    """Interactive option that reads from the user."""
    value = parse_int(input("Enter an integer: "))
    if value is not None:
        print("You entered:", value)


if __name__ == "__main__":
    # Non-interactive demo with example values.
    for sample in ["42", "hello", "3.14", "-7"]:
        print(f"input={sample!r} -> result={parse_int(sample)}")

    # Uncomment to try interactively:
    # interactive()
