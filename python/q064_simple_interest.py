"""
Question 64
Difficulty: Easy
Question: Calculate simple interest from principal, rate and time.
Solution for Python Logic-Building Question Bank
"""


def simple_interest(principal, rate, time):
    """Return simple interest: SI = (P * R * T) / 100."""
    return (principal * rate * time) / 100


if __name__ == "__main__":
    principal = 10000    # amount
    rate = 5             # annual rate in percent
    time = 3             # time in years

    interest = simple_interest(principal, rate, time)
    print(f"Principal        : {principal}")
    print(f"Rate             : {rate}%")
    print(f"Time             : {time} years")
    print(f"Simple Interest  : {interest:.2f}")
    print(f"Total Amount     : {principal + interest:.2f}")
