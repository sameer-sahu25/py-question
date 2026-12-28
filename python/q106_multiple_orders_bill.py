"""
Question 106 (Medium): Accept multiple orders and calculate the bill.
Solution for Python Logic-Building Question Bank
"""

MENU = {
    "Coffee": 3.50,
    "Sandwich": 5.00,
    "Cake": 4.25,
    "Juice": 2.75,
}


def calculate_bill(orders):
    """orders: list of (item, quantity). Return total bill and itemized list."""
    total = 0.0
    itemized = []
    for item, quantity in orders:
        if item not in MENU:
            print(f"Skipping unknown item: {item}")
            continue
        line_total = MENU[item] * quantity
        total += line_total
        itemized.append((item, quantity, line_total))
    return total, itemized


if __name__ == "__main__":
    orders = [
        ("Coffee", 2),
        ("Sandwich", 1),
        ("Cake", 3),
        ("Juice", 2),
    ]

    print("Orders:")
    total, itemized = calculate_bill(orders)
    for item, quantity, line_total in itemized:
        print(f"  {quantity} x {item} = ${line_total:.2f}")

    print(f"\nTotal bill: ${total:.2f}")
