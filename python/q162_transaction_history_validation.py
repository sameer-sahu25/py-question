"""
Question 162 (Medium): Add a transaction history and validate positive amounts.

Solution for Python Logic-Building Question Bank
"""


class Account:
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance
        self.history = []  # each entry: (type, amount)

    def _valid_amount(self, amount):
        # Only positive numbers are accepted.
        return isinstance(amount, (int, float)) and amount > 0

    def deposit(self, amount):
        if not self._valid_amount(amount):
            print(f"Rejected deposit of {amount}: amount must be positive.")
            return
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if not self._valid_amount(amount):
            print(f"Rejected withdrawal of {amount}: amount must be positive.")
            return
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def show_balance(self):
        print(f"{self.name}'s balance: {self.balance:.2f}")

    def show_history(self):
        print("Transaction history:")
        for kind, amount in self.history:
            print(f"  {kind:>8}: {amount:.2f}")


if __name__ == "__main__":
    acc = Account("Asha", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    acc.deposit(-50)   # invalid -> rejected
    acc.withdraw(0)    # invalid -> rejected
    acc.show_balance()
    acc.show_history()
