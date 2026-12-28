"""
Question 14 (Easy)

Question: Take two numbers and print their sum.

Solution for Python Logic-Building Question Bank
"""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def interactive():
    """Interactive version: reads two numbers from the user."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Sum =", add(a, b))


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        print("Sum =", add(7, 5))
