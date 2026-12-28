"""
Question 57 - Medium
Print a simple receipt with aligned item names, quantities and prices.

Solution for Python Logic-Building Question Bank
"""


def print_receipt(items):
    """Print a receipt; items is a list of (name, quantity, unit_price)."""
    header = f"{'Item':<12}{'Qty':>5}{'Price':>10}{'Total':>10}"
    print(header)
    print("-" * len(header))

    grand_total = 0
    for name, quantity, unit_price in items:
        line_total = quantity * unit_price
        grand_total += line_total
        # Align name left, numbers right.
        print(f"{name:<12}{quantity:>5}{unit_price:>10.2f}{line_total:>10.2f}")

    print("-" * len(header))
    print(f"{'Grand Total':<27}{grand_total:>10.2f}")


def run_interactive():
    """Collect items from the user and print a receipt."""
    items = []
    while True:
        name = input("Item name (or 'done' to finish): ").strip()
        if name.lower() == "done":
            break
        quantity = int(input("Quantity: "))
        unit_price = float(input("Unit price: "))
        items.append((name, quantity, unit_price))
    print()
    print_receipt(items)


if __name__ == "__main__":
    # Non-interactive demo with a small sample receipt.
    print("Receipt demo\n")
    print_receipt([
        ("Apple", 3, 0.50),
        ("Bread", 1, 2.25),
        ("Milk", 2, 1.80),
    ])

    # Uncomment the next line to try the interactive version.
    # run_interactive()
