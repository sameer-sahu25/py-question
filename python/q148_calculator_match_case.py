"""
Question 148 (Easy)
Build a calculator menu using match-case.
Solution for Python Logic-Building Question Bank
"""


def calculate(choice, a, b):
    """Perform the selected operation using match-case (Python 3.10+)."""
    match choice:
        case "1":
            return a + b
        case "2":
            return a - b
        case "3":
            return a * b
        case "4":
            if b == 0:
                return "Cannot divide by zero"
            return a / b
        case _:
            return "Invalid choice"


def show_menu():
    print("--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")


def run_interactive():
    """Interactive menu-driven calculator using match-case."""
    show_menu()
    choice = input("Enter choice (1-4): ").strip()
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", calculate(choice, a, b))
    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    # Non-interactive demo
    print("Demo results:")
    print("1 (Add)      :", calculate("1", 10, 5))
    print("2 (Subtract) :", calculate("2", 10, 5))
    print("3 (Multiply) :", calculate("3", 10, 5))
    print("4 (Divide)   :", calculate("4", 10, 5))
    print("9 (Invalid)  :", calculate("9", 10, 5))

    # Optional interactive mode
    if input("\nRun interactive calculator? (y/n): ").strip().lower() == "y":
        run_interactive()
