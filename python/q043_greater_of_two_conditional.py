"""
Question 43 - Easy
Choose the greater of two numbers using a conditional expression.

Solution for Python Logic-Building Question Bank
"""


def greater_of_two(a, b):
    """Return the larger of the two numbers using a conditional expression."""
    return a if a >= b else b


def run_interactive():
    """Ask for two numbers and print the greater one."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Greater number:", greater_of_two(a, b))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Greater of two numbers demo")
    print("3 and 7 ->", greater_of_two(3, 7))
    print("10 and 2 ->", greater_of_two(10, 2))
    print("5 and 5 ->", greater_of_two(5, 5))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
