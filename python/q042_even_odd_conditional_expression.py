"""
Question 42 - Easy
Use a conditional expression to find whether a number is even or odd.

Solution for Python Logic-Building Question Bank
"""


def even_or_odd(number):
    """Return 'Even' or 'Odd' using a single conditional expression."""
    return "Even" if number % 2 == 0 else "Odd"


def run_interactive():
    """Ask for a number and print whether it is even or odd."""
    number = int(input("Enter an integer: "))
    print(f"{number} is {even_or_odd(number)}.")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Even or odd demo")
    for number in (0, 1, 4, 7, 10):
        print(f"{number} -> {even_or_odd(number)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
