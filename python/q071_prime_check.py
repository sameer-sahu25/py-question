"""
Question 71
Difficulty: Medium
Question: Check whether a number is prime.
Solution for Python Logic-Building Question Bank
"""


def is_prime(number):
    """Return True if number is a prime number, else False."""
    if number < 2:
        return False
    if number < 4:
        return True  # 2 and 3 are prime
    if number % 2 == 0:
        return False
    # check odd divisors up to the square root
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


if __name__ == "__main__":
    for value in [1, 2, 9, 17, 20, 29, 97]:
        print(f"{value:>3} -> {'prime' if is_prime(value) else 'not prime'}")
