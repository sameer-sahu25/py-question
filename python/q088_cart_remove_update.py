"""
Question 88
Difficulty: Medium
Question: Add item removal and quantity updates.
Solution for Python Logic-Building Question Bank
"""


def cart_total(cart):
    """Return the total cost of the cart."""
    return sum(item["price"] * item["qty"] for item in cart)


def remove_item(cart, name):
    """Remove an item by name. Return True if removed."""
    for item in cart:
        if item["name"].lower() == name.lower():
            cart.remove(item)
            return True
    return False


def update_quantity(cart, name, qty):
    """Update the quantity of an item by name. Return True if updated."""
    for item in cart:
        if item["name"].lower() == name.lower():
            item["qty"] = qty
            return True
    return False


def show(cart):
    """Print the cart contents and running total."""
    print(f"{'Item':<10}{'Price':>8}{'Qty':>5}{'Line Total':>12}")
    for item in cart:
        line_total = item["price"] * item["qty"]
        print(f"{item['name']:<10}{item['price']:>8.2f}{item['qty']:>5}{line_total:>12.2f}")
    print("-" * 35)
    print(f"{'TOTAL':<10}{'':>20}{cart_total(cart):>12.2f}")


if __name__ == "__main__":
    cart = [
        {"name": "Apple", "price": 0.50, "qty": 6},
        {"name": "Bread", "price": 2.00, "qty": 1},
        {"name": "Milk", "price": 1.25, "qty": 2},
    ]

    print("Initial cart:")
    show(cart)

    print("\nUpdate Milk quantity to 4:")
    update_quantity(cart, "Milk", 4)
    show(cart)

    print("\nRemove Bread:")
    remove_item(cart, "Bread")
    show(cart)
