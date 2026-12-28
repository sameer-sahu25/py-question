"""
Question 31 - Medium
Keep asking for calculations until the user chooses to exit; handle division by zero.

Solution for Python Logic-Building Question Bank
"""


def calculate(a, b, operator):
    """Return the arithmetic result, guarding against division by zero."""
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
    return "Error: unknown operator"


def run_interactive():
    """Loop until the user types 'exit' after the operator prompt."""
    print("Looping calculator. Type 'exit' as the operator to quit.")
    while True:
        first = input("Enter first number: ").strip()
        operator = input("Enter operator (+ - * / % ** //) or 'exit': ").strip()
        if operator.lower() == "exit":
            print("Goodbye!")
            break
        second = input("Enter second number: ").strip()
        # Basic numeric validation so bad input does not crash the loop.
        if not (first.replace(".", "", 1).replace("-", "", 1).isdigit()
                and second.replace(".", "", 1).replace("-", "", 1).isdigit()):
            print("Error: please enter valid numbers.")
            continue
        print("Result:", calculate(float(first), float(second), operator))


if __name__ == "__main__":
    # Non-interactive demo simulating a short session (no input() needed).
    print("Looping calculator demo (simulated session)")
    session = [
        (10, 3, "/"),
        (10, 0, "/"),
        (4, 5, "**"),
    ]
    for a, b, op in session:
        print(f"{a} {op} {b} =", calculate(a, b, op))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
