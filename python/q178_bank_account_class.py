"""
Question 178 (Medium): Create a BankAccount class with deposit(), withdraw() and
show_balance().

Solution for Python Logic-Building Question Bank
"""


class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return
        if amount > self.balance:
            print("Insufficient funds.")
            return
        self.balance -= amount

    def show_balance(self):
        print(f"{self.owner}: {self.balance:.2f}")


if __name__ == "__main__":
    acc = BankAccount("Asha", 500)
    acc.show_balance()
    acc.deposit(300)
    acc.show_balance()
    acc.withdraw(200)
    acc.show_balance()
    acc.withdraw(1000)  # insufficient
