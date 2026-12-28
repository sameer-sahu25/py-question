"""
Question 216 - Medium
Q: Create a program that keeps asking for valid numeric input.
Solution for Python Logic-Building Question Bank
"""


def request_number(prompts):
    """Keep asking until a valid number is given.

    `prompts` is an iterable of inputs used by the demo so it runs without
    manual typing. In real use, replace with input().
    """
    iterator = iter(prompts)
    while True:
        try:
            raw = next(iterator)
        except StopIteration:
            # Demo ran out of canned answers; stop gracefully.
            print("No more demo inputs.")
            return None
        try:
            return float(raw)
        except ValueError:
            print(f"'{raw}' is not numeric, please try again.")


def interactive():
    """Real interactive version using input()."""
    while True:
        try:
            return float(input("Enter a number: "))
        except ValueError:
            print("Invalid input, please enter a number.")


if __name__ == "__main__":
    # Non-interactive demo: bad inputs first, then a valid one.
    result = request_number(["abc", "", "12x", "4.5"])
    print("Accepted number:", result)

    # Uncomment for interactive use:
    # print("Accepted number:", interactive())
