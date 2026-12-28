"""
Question 155 (Medium)
Split a calculator into modules for operations and user interface.
Solution for Python Logic-Building Question Bank

This is the 'user interface' module. It imports the operations module
(q155_calculator_operations.py) and handles input/output and the menu.
"""

from q155_calculator_operations import OPERATIONS


def show_menu():
    print("--- Calculator ---")
    for key, (name, _) in OPERATIONS.items():
        print(f"{key}. {name}")


def run_interactive():
    """Interactive calculator interface."""
    while True:
        show_menu()
        print("q. Quit")
        choice = input("Enter choice: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid choice.")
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


if __name__ == "__main__":
    # Non-interactive demo
    a, b = 20, 5
    print("Demo results:")
    for key, (name, func) in OPERATIONS.items():
        print(f"  {name}({a}, {b}) = {func(a, b)}")

    # Optional interactive mode
    if input("\nRun interactive calculator? (y/n): ").strip().lower() == "y":
        run_interactive()
