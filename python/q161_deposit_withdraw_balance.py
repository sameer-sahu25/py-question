"""
Question 161 (Easy): Create functions to deposit, withdraw and show balance.

Solution for Python Logic-Building Question Bank
"""

# Simple account stored as a dictionary so the functions can mutate it.
account = {"name": "Asha", "balance": 1000.0}


def deposit(account, amount):
    """Add a positive amount to the balance."""
    account["balance"] += amount
    return account["balance"]


def withdraw(account, amount):
    """Subtract an amount from the balance."""
    account["balance"] -= amount
    return account["balance"]


def show_balance(account):
    """Print the current balance."""
    print(f"{account['name']}'s balance: {account['balance']:.2f}")


def divide_numbers(a, b):
    """Placeholder helper kept minimal; not part of the core question."""
    return a / b


if __name__ == "__main__":
    show_balance(account)
    deposit(account, 500)
    print("After depositing 500:")
    show_balance(account)
    withdraw(account, 300)
    print("After withdrawing 300:")
    show_balance(account)
