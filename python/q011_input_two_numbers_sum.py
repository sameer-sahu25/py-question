"""
Question 11 (Medium)

Question: Take two numbers as input and calculate their sum without concatenating strings.

Solution for Python Logic-Building Question Bank
"""


def sum_of_two(num1, num2):
    """Return the numeric sum of two numbers."""
    return num1 + num2


def interactive():
    """Interactive version: reads numbers as input and adds them numerically."""
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Sum =", sum_of_two(num1, num2))


if __name__ == "__main__":
    # Non-interactive demo with sample values.
    # input() returns strings, so we convert to float/int before adding,
    # otherwise "3" + "4" would concatenate to "34".
    DEMO = True

    if DEMO:
        sample1, sample2 = "3", "4"
        print(f"Raw concatenation would give: {sample1 + sample2}")
        print(f"Numeric sum of {sample1} and {sample2} =", sum_of_two(float(sample1), float(sample2)))
    else:
        interactive()
