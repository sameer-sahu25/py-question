"""
Question 4 (Medium)

Question: Display the result of a simple expression and explain the order of operations.

Solution for Python Logic-Building Question Bank
"""


def evaluate_expression():
    """Evaluate a sample expression and explain the operator precedence used."""
    expression = 2 + 3 * 4 ** 2 - 6 / 3
    result = 2 + 3 * 4 ** 2 - 6 / 3

    print(f"Expression: {expression}")
    print(f"Result: {result}")
    print()
    print("Order of operations followed (PEMDAS / BODMAS):")
    print("  1. Parentheses () are evaluated first (none here).")
    print("  2. Exponents: 4 ** 2 = 16")
    print("  3. Multiplication/Division left to right: 3 * 16 = 48, 6 / 3 = 2.0")
    print("  4. Addition/Subtraction left to right: 2 + 48 - 2.0 = 48.0")
    return result


if __name__ == "__main__":
    evaluate_expression()
