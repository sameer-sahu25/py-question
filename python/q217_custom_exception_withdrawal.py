"""
Question 217 - Medium
Q: Define and raise a custom exception for an invalid bank withdrawal.
Solution for Python Logic-Building Question Bank
"""


class InvalidWithdrawalError(Exception):
    """Raised when a withdrawal amount is invalid for the account."""
    pass


class BankAccount:
    def __init__(self, balance=0.0):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidWithdrawalError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise InvalidWithdrawalError(
                f"Insufficient funds: requested {amount}, available {self.balance}."
            )
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    account = BankAccount(100.0)

    for amount in [30, -5, 500]:
        try:
            new_balance = account.withdraw(amount)
            print(f"Withdrew {amount}, new balance = {new_balance}")
        except InvalidWithdrawalError as err:
            print(f"Withdrawal of {amount} failed: {err}")
