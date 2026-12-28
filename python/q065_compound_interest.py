"""
Question 65
Difficulty: Medium
Question: Calculate compound interest using principal, annual rate, time and compounding frequency.
Solution for Python Logic-Building Question Bank
"""


def compound_interest(principal, rate, time, n=1):
    """Return compound interest: CI = P * (1 + r/n)^(n*t) - P.

    rate is the annual rate in percent, n is the compounding periods per year.
    """
    r = rate / 100
    amount = principal * (1 + r / n) ** (n * time)
    return amount - principal


if __name__ == "__main__":
    principal = 10000
    rate = 5
    time = 3
    n = 4  # quarterly compounding

    ci = compound_interest(principal, rate, time, n)
    print(f"Principal           : {principal}")
    print(f"Annual Rate         : {rate}%")
    print(f"Time                : {time} years")
    print(f"Compounding / year  : {n}")
    print(f"Compound Interest   : {ci:.2f}")
    print(f"Total Amount        : {principal + ci:.2f}")
