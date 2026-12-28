"""
Question 136 (Easy)
Iterate through a list, string and tuple.
Solution for Python Logic-Building Question Bank
"""


def iterate_over(container, label):
    """Iterate and print each element of the container."""
    print(f"Iterating over {label}:")
    for item in container:
        print(f"  {item}")


if __name__ == "__main__":
    # Non-interactive demo
    iterate_over([10, 20, 30], "a list")
    iterate_over("Python", "a string")
    iterate_over((1, 2, 3), "a tuple")
