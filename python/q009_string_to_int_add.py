"""
Question 9 (Easy)

Question: Convert the string '125' into an integer and add 25.

Solution for Python Logic-Building Question Bank
"""


def convert_and_add(text, addend):
    """Convert a numeric string to int, add addend and return the result."""
    number = int(text)
    return number + addend


if __name__ == "__main__":
    text_value = "125"
    result = convert_and_add(text_value, 25)
    print(f"String value        : '{text_value}' (type {type(text_value).__name__})")
    print(f"After int()         : {int(text_value)} (type {type(int(text_value)).__name__})")
    print(f"{int(text_value)} + 25 = {result}")
