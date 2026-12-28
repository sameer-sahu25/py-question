"""
Question 107 (Medium): Add quantities, discounts and tax to the bill.
Solution for Python Logic-Building Question Bank
"""

MENU = {
    "Coffee": 3.50,
    "Sandwich": 5.00,
    "Cake": 4.25,
    "Juice": 2.75,
}


def calculate_bill(orders, discount_percent=0.0, tax_percent=0.0):
    """Calculate subtotal, discount, tax and final total."""
    subtotal = 0.0
    for item, quantity in orders:
        if item in MENU:
            subtotal += MENU[item] * quantity

    discount = subtotal * (discount_percent / 100)
    after_discount = subtotal - discount
    tax = after_discount * (tax_percent / 100)
    total = after_discount + tax

    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
    }


if __name__ == "__main__":
    orders = [
        ("Coffee", 2),
        ("Sandwich", 1),
        ("Cake", 3),
        ("Juice", 2),
    ]

    bill = calculate_bill(orders, discount_percent=10, tax_percent=5)

    print("Bill Summary")
    print(f"  Subtotal        : ${bill['subtotal']:.2f}")
    print(f"  Discount (10%)  : -${bill['discount']:.2f}")
    print(f"  Tax (5%)        : +${bill['tax']:.2f}")
    print(f"  Final total     : ${bill['total']:.2f}")
