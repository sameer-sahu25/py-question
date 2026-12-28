"""
Question 56 - Easy
Display a number with comma separators.

Solution for Python Logic-Building Question Bank
"""


def with_commas(number):
    """Return the integer formatted with thousands separators."""
    return f"{number:,}"


def run_interactive():
    """Ask for a number and print it with comma separators."""
    number = int(input("Enter an integer: "))
    print("Formatted:", with_commas(number))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Comma separators demo")
    for number in (1000, 1234567, 999, 1000000000):
        print(f"{number} -> {with_commas(number)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
