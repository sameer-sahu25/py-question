"""
Question 128 (Medium)
Create a function that generates a profile with optional city and course values.
Solution for Python Logic-Building Question Bank
"""


def create_profile(name, age, city="Not specified", course="Not specified"):
    """Return a profile dictionary with optional city and course values."""
    return {
        "name": name,
        "age": age,
        "city": city,
        "course": course,
    }


if __name__ == "__main__":
    # Non-interactive demo
    print(create_profile("Alice", 21))                       # optional values default
    print(create_profile("Bob", 23, "Mumbai"))
    print(create_profile("Carol", 22, course="Data Science"))
    print(create_profile("Dave", 24, city="Delhi", course="AI/ML"))
