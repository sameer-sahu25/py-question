"""
Question 129 (Easy)
Call a function using keyword arguments in a different order.
Solution for Python Logic-Building Question Bank
"""


def introduce(name, age, city):
    """Print details; positional order is name, age, city."""
    print(f"{name} is {age} years old and lives in {city}.")


if __name__ == "__main__":
    # Non-interactive demo
    # Positional order
    introduce("Alice", 25, "Paris")

    # Keyword arguments supplied in a different order still map correctly
    introduce(city="Tokyo", name="Bob", age=30)
    introduce(age=28, city="Berlin", name="Carol")
