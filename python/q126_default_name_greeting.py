"""
Question 126 (Easy)
Write a greeting function with a default name.
Solution for Python Logic-Building Question Bank
"""


def greet(name="Guest"):
    """Greet the given name, defaulting to 'Guest' when none is provided."""
    print(f"Hello, {name}! Nice to meet you.")


if __name__ == "__main__":
    # Non-interactive demo
    greet()               # uses default
    greet("Alice")        # custom name
    greet(name="Bob")     # keyword argument
