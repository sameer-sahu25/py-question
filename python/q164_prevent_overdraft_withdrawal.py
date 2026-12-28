"""
Question 164 (Medium): Prevent withdrawals that exceed the available balance.

Solution for Python Logic-Building Question Bank
"""


class Account:
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def withdraw(self, amount):
        # Guard: never let the balance go negative.
        if amount > self.balance:
            print(f"Withdrawal of {amount:.2f} denied: insufficient funds "
                  f"(balance {self.balance:.2f}).")
            return False
        self.balance -= amount
        print(f"Withdrew {amount:.2f}. New balance: {self.balance:.2f}")
        return True


if __name__ == "__main__":
    acc = Account("Asha", 1000)
    acc.withdraw(400)   # allowed
    acc.withdraw(700)   # denied -> exceeds balance
    acc.withdraw(600)   # allowed -> exactly empties the balance
    acc.withdraw(1)     # denied -> no funds left
