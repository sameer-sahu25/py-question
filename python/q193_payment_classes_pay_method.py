"""
Question 193 (Medium): Create different payment classes with a common pay()
method.

Solution for Python Logic-Building Question Bank
"""


class CreditCard:
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card.")


class UPI:
    def pay(self, amount):
        print(f"Paid {amount} using UPI.")


class Cash:
    def pay(self, amount):
        print(f"Paid {amount} in Cash.")


if __name__ == "__main__":
    for method in (CreditCard(), UPI(), Cash()):
        method.pay(250)  # each class honours the same pay() contract
