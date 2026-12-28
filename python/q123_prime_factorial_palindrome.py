"""
Question 123 (Medium)
Write separate functions for prime checking, factorial and palindrome checking.
Solution for Python Logic-Building Question Bank
"""


def is_prime(number):
    """Return True if number is prime, otherwise False."""
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def factorial(number):
    """Return the factorial of a non-negative integer."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def is_palindrome(text):
    """Return True if the text reads the same forwards and backwards."""
    cleaned = str(text).lower().replace(" ", "")
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    # Non-interactive demo
    print("Prime checks:")
    for value in (1, 2, 7, 10, 13, 21):
        print(f"  is_prime({value}) = {is_prime(value)}")

    print("Factorials:")
    for value in (0, 1, 5, 6):
        print(f"  factorial({value}) = {factorial(value)}")

    print("Palindrome checks:")
    for value in ("madam", "python", "racecar", "No lemon no melon"):
        print(f"  is_palindrome({value!r}) = {is_palindrome(value)}")
