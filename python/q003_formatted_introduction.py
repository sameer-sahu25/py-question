"""
Question 3 (Medium)

Question: Print a formatted introduction using multiple variables.

Solution for Python Logic-Building Question Bank
"""


def make_introduction(name, age, city, hobby):
    """Return a formatted introduction string built from several variables."""
    return (
        f"Hello! My name is {name}. I am {age} years old.\n"
        f"I live in {city} and I love {hobby}."
    )


if __name__ == "__main__":
    intro = make_introduction("Ravi", 25, "Mumbai", "playing guitar")
    print(intro)
