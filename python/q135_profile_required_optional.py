"""
Question 135 (Medium)
Build a profile-printing function that accepts required details and optional keyword details.
Solution for Python Logic-Building Question Bank
"""


def print_profile(name, age, **extra_details):
    """Print required details then any optional keyword details."""
    print(f"Name: {name}")
    print(f"Age : {age}")
    if extra_details:
        print("Additional details:")
        for key, value in extra_details.items():
            print(f"  {key}: {value}")
    else:
        print("No additional details provided.")
    print("-" * 25)


if __name__ == "__main__":
    # Non-interactive demo
    print_profile("Alice", 25)
    print_profile("Bob", 30, city="Tokyo", course="AI", hobby="Chess")
