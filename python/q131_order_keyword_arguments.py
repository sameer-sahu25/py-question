"""
Question 131 (Medium)
Write a function for an order where delivery address and payment method are keyword arguments.
Solution for Python Logic-Building Question Bank
"""


def place_order(item, quantity, *, delivery_address, payment_method):
    """Create an order. Delivery address and payment method are keyword-only args."""
    order = {
        "item": item,
        "quantity": quantity,
        "delivery_address": delivery_address,
        "payment_method": payment_method,
    }
    return order


if __name__ == "__main__":
    # Non-interactive demo
    print(place_order("Laptop", 1, delivery_address="12 MG Road", payment_method="UPI"))
    print(place_order("Mouse", 3, delivery_address="5 Park Street", payment_method="Card"))
