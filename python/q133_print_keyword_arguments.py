"""
Question 133 (Easy)
Write a function that prints all keyword arguments.
Solution for Python Logic-Building Question Bank
"""


def show_details(**details):
    """Print every keyword argument received."""
    if not details:
        print("No keyword arguments were provided.")
        return
    for key, value in details.items():
        print(f"{key} = {value}")


if __name__ == "__main__":
    # Non-interactive demo
    show_details(name="Alice", age=25, city="Paris")
    print("-" * 20)
    show_details(language="Python", level="Intermediate")
