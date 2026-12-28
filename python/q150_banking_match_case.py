"""
Question 150 (Medium)
Create a menu-driven banking application using match-case.
Solution for Python Logic-Building Question Bank
"""


class BankAccount:
    """A simple bank account with balance operations."""

    def __init__(self, balance=0.0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds."
        self.balance -= amount
        return f"Withdrew {amount}. New balance: {self.balance}"

    def show_balance(self):
        return f"Current balance: {self.balance}"


def handle(account, choice, amount=0.0):
    """Process a banking command using match-case."""
    match choice:
        case "1":
            return account.deposit(amount)
        case "2":
            return account.withdraw(amount)
        case "3":
            return account.show_balance()
        case "4":
            return "Exiting. Thank you!"
        case _:
            return "Invalid option."


def run_interactive():
    account = BankAccount(1000.0)
    while True:
        print("\n--- Bank Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "4":
            print(handle(account, choice))
            break
        if choice == "3":
            print(handle(account, choice))
            continue
        try:
            amount = float(input("Enter amount: "))
            print(handle(account, choice, amount))
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    # Non-interactive demo
    account = BankAccount(1000.0)
    print(handle(account, "3"))
    print(handle(account, "1", 500))
    print(handle(account, "2", 300))
    print(handle(account, "2", 5000))
    print(handle(account, "9"))

    # Optional interactive mode
    if input("\nRun interactive bank app? (y/n): ").strip().lower() == "y":
        run_interactive()
