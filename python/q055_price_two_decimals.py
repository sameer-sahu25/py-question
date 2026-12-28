"""
Question 55 - Easy
Print a price with exactly two decimal places.

Solution for Python Logic-Building Question Bank
"""


def format_price(amount):
    """Return the price formatted with exactly two decimal places."""
    return f"${amount:.2f}"


def run_interactive():
    """Ask for a price and print it formatted to two decimals."""
    amount = float(input("Enter a price: "))
    print("Formatted price:", format_price(amount))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Two decimal places demo")
    for amount in (5, 12.5, 3.14159, 100):
        print(f"{amount} -> {format_price(amount)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
