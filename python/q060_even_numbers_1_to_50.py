"""
Question 60
Difficulty: Easy
Question: Print all even numbers from 1 to 50.
Solution for Python Logic-Building Question Bank
"""


def print_even_numbers(limit=50):
    """Print every even number from 1 up to limit."""
    for num in range(2, limit + 1, 2):
        print(num)


if __name__ == "__main__":
    print("Even numbers from 1 to 50:")
    print_even_numbers(50)
