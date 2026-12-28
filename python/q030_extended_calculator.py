"""
Question 30 - Medium
Extend it to support modulus, exponentiation and floor division.

Solution for Python Logic-Building Question Bank
"""


def calculate(a, b, operator):
    """Apply an arithmetic operator and return the result.

    Supported operators: +  -  *  /  %  **  //
    """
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
    elif operator == "%":
        if b == 0:
            return "Error: division by zero"
        return a % b
    elif operator == "**":
        return a ** b
    elif operator == "//":
        if b == 0:
            return "Error: division by zero"
        return a // b
    else:
        return "Error: unknown operator"


def run_interactive():
    """Interactive calculator that keeps asking for one calculation."""
    a = float(input("Enter first number: "))
    operator = input("Enter operator (+ - * / % ** //): ").strip()
    b = float(input("Enter second number: "))
    print("Result:", calculate(a, b, operator))


if __name__ == "__main__":
    # Non-interactive demo covering the extended operators.
    print("Extended calculator demo")
    print("10 + 3 =", calculate(10, 3, "+"))
    print("10 % 3 =", calculate(10, 3, "%"))
    print("2 ** 10 =", calculate(2, 10, "**"))
    print("10 // 3 =", calculate(10, 3, "//"))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
