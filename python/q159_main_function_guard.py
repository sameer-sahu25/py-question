"""
Question 159 (Easy)
Create a Python file with a main() function and main guard.
Solution for Python Logic-Building Question Bank
"""


def greet(name):
    return f"Hello, {name}!"


def main():
    """Entry point of the program."""
    print("Program started via main().")
    print(greet("World"))
    print(greet("Python Learner"))


if __name__ == "__main__":
    # This block runs ONLY when the file is executed directly,
    # not when it is imported as a module.
    main()
