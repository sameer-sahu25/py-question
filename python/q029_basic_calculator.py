"""
Question 29 - Easy
Build a calculator for addition, subtraction, multiplication and division.

Solution for Python Logic-Building Question Bank
"""


def calculate(a, b, operator):
    """Apply one of +, -, *, / on the two numbers and return the result."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Error: division by zero"
        return a / b
    else:
        return "Error: unknown operator"


def run_interactive():
    """Interactive calculator that keeps asking for one calculation."""
    a = float(input("Enter first number: "))
    operator = input("Enter operator (+ - * /): ").strip()
    b = float(input("Enter second number: "))
    print("Result:", calculate(a, b, operator))


if __name__ == "__main__":
    # Non-interactive demo showing every supported operation.
    print("Basic calculator demo")
    print("10 + 5 =", calculate(10, 5, "+"))
    print("10 - 5 =", calculate(10, 5, "-"))
    print("10 * 5 =", calculate(10, 5, "*"))
    print("10 / 5 =", calculate(10, 5, "/"))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
