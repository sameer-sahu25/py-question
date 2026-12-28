"""
Question 87
Difficulty: Medium
Question: Store item names, prices and quantities, then calculate the total.
Solution for Python Logic-Building Question Bank
"""


def cart_total(cart):
    """cart is a list of dicts with 'name', 'price' and 'qty'. Return total."""
    total = 0
    for item in cart:
        line_total = item["price"] * item["qty"]
        total += line_total
    return total


if __name__ == "__main__":
    cart = [
        {"name": "Apple", "price": 0.50, "qty": 6},
        {"name": "Bread", "price": 2.00, "qty": 1},
        {"name": "Milk", "price": 1.25, "qty": 2},
    ]

    print(f"{'Item':<10}{'Price':>8}{'Qty':>5}{'Line Total':>12}")
    for item in cart:
        line_total = item["price"] * item["qty"]
        print(f"{item['name']:<10}{item['price']:>8.2f}{item['qty']:>5}{line_total:>12.2f}")

    print("-" * 35)
    print(f"{'TOTAL':<10}{'':>20}{cart_total(cart):>12.2f}")
