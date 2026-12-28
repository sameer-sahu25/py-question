"""
Question 89
Difficulty: Medium
Question: Apply a discount when the cart total crosses a specified threshold.
Solution for Python Logic-Building Question Bank
"""


def cart_total(cart):
    """Return the raw total cost of the cart."""
    return sum(item["price"] * item["qty"] for item in cart)


def apply_discount(total, threshold=50, discount_rate=10):
    """Apply a percentage discount if total >= threshold. Returns (final, discount)."""
    if total >= threshold:
        discount = total * discount_rate / 100
        return total - discount, discount
    return total, 0.0


if __name__ == "__main__":
    cart = [
        {"name": "Apple", "price": 0.50, "qty": 6},
        {"name": "Bread", "price": 2.00, "qty": 5},
        {"name": "Milk", "price": 1.25, "qty": 4},
        {"name": "Cheese", "price": 8.00, "qty": 3},
    ]

    total = cart_total(cart)
    final, discount = apply_discount(total, threshold=50, discount_rate=10)

    print(f"Cart total     : {total:.2f}")
    print(f"Threshold      : >= 50.00 -> 10% off")
    print(f"Discount given : {discount:.2f}")
    print(f"Amount payable : {final:.2f}")
