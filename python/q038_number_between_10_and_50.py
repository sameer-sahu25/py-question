"""
Question 38 - Easy
Check whether a number is between 10 and 50.

Solution for Python Logic-Building Question Bank
"""


def is_between_10_and_50(number):
    """Return True if 10 <= number <= 50, otherwise False."""
    return 10 <= number <= 50


def run_interactive():
    """Ask for a number and report whether it is in range."""
    number = float(input("Enter a number: "))
    if is_between_10_and_50(number):
        print(f"{number} is between 10 and 50.")
    else:
        print(f"{number} is NOT between 10 and 50.")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Between 10 and 50 demo")
    for number in (5, 10, 30, 50, 75):
        print(f"{number}: {is_between_10_and_50(number)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
