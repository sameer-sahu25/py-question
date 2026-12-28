"""
Question 72
Difficulty: Easy
Question: Print a countdown from 10 to 1.
Solution for Python Logic-Building Question Bank
"""


def countdown(start=10):
    """Print a countdown from start down to 1, then 'Liftoff!'."""
    for number in range(start, 0, -1):
        print(number)
    print("Liftoff!")


if __name__ == "__main__":
    countdown(10)
