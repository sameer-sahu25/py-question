"""
Question 124 (Medium)
Create a menu-driven calculator using functions.
Solution for Python Logic-Building Question Bank
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}


def run_calculator():
    """Interactive menu-driven calculator."""
    while True:
        print("\n--- Calculator Menu ---")
        for key, (name, _) in OPERATIONS.items():
            print(f"{key}. {name}")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid choice, please try again.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            name, func = OPERATIONS[choice]
            print(f"{name} result: {func(a, b)}")
        except ValueError:
            print("Please enter valid numbers.")
        except ZeroDivisionError as error:
            print(error)


def demo():
    """Non-interactive demonstration of the calculator functions."""
    a, b = 12, 4
    for key, (name, func) in OPERATIONS.items():
        print(f"{name}({a}, {b}) = {func(a, b)}")


if __name__ == "__main__":
    # Non-interactive demo first, then offer the interactive menu.
    demo()
    answer = input("\nRun interactive calculator? (y/n): ").strip().lower()
    if answer == "y":
        run_calculator()
