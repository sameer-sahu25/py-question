"""
Question 66
Difficulty: Medium
Question: Compare simple and compound interest for the same inputs and display the difference.
Solution for Python Logic-Building Question Bank
"""


def simple_interest(principal, rate, time):
    """Simple interest: SI = (P * R * T) / 100."""
    return (principal * rate * time) / 100


def compound_interest(principal, rate, time, n=1):
    """Compound interest: CI = P * (1 + r/n)^(n*t) - P."""
    r = rate / 100
    amount = principal * (1 + r / n) ** (n * time)
    return amount - principal


if __name__ == "__main__":
    principal = 10000
    rate = 5
    time = 3
    n = 1  # annual compounding for a fair comparison

    si = simple_interest(principal, rate, time)
    ci = compound_interest(principal, rate, time, n)

    print(f"Principal           : {principal}")
    print(f"Rate                : {rate}%")
    print(f"Time                : {time} years")
    print(f"Simple Interest     : {si:.2f}")
    print(f"Compound Interest   : {ci:.2f}")
    print(f"Difference (CI-SI)  : {ci - si:.2f}")
