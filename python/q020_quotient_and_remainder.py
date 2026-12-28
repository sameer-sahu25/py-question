"""
Question 20 (Easy)

Question: Find quotient and remainder when one integer is divided by another.

Solution for Python Logic-Building Question Bank
"""


def divide(dividend, divisor):
    """Return the quotient and remainder of integer division."""
    quotient = dividend // divisor
    remainder = dividend % divisor
    return quotient, remainder


if __name__ == "__main__":
    dividend = 29
    divisor = 5

    quotient, remainder = divide(dividend, divisor)
    print(f"Dividend : {dividend}")
    print(f"Divisor  : {divisor}")
    print(f"Quotient : {quotient}")
    print(f"Remainder: {remainder}")
    print(f"Check    : {divisor} * {quotient} + {remainder} = {divisor * quotient + remainder}")
