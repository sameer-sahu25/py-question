"""
Question 127 (Medium)
Create a function that calculates a bill with a default tax rate.
Solution for Python Logic-Building Question Bank
"""


def calculate_bill(amount, tax_rate=0.18):
    """Return the total bill = amount + tax (tax_rate defaults to 18%)."""
    tax = amount * tax_rate
    return amount + tax, tax


if __name__ == "__main__":
    # Non-interactive demo
    amount = 1000

    total, tax = calculate_bill(amount)             # default tax rate
    print(f"Amount: {amount}, default tax: {tax:.2f}, total: {total:.2f}")

    total, tax = calculate_bill(amount, 0.05)       # custom tax rate
    print(f"Amount: {amount}, tax@5%: {tax:.2f}, total: {total:.2f}")

    total, tax = calculate_bill(amount, tax_rate=0.28)
    print(f"Amount: {amount}, tax@28%: {tax:.2f}, total: {total:.2f}")
