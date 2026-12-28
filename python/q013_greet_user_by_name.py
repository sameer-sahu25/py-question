"""
Question 13 (Easy)

Question: Ask the user for their name and greet them.

Solution for Python Logic-Building Question Bank
"""


def greet(name):
    """Return a greeting message for the given name."""
    return f"Hello, {name}! Welcome."


def interactive():
    """Interactive version: prompts the user for their name."""
    name = input("Enter your name: ")
    print(greet(name))


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        print(greet("Sam"))
