"""
Question 8 (Medium)

Question: Create a bill using item name, quantity and price variables.

Solution for Python Logic-Building Question Bank
"""


def create_bill(item_name, quantity, price_per_unit):
    """Return the total bill amount for the given item."""
    return quantity * price_per_unit


if __name__ == "__main__":
    item_name = "Notebook"
    quantity = 4
    price_per_unit = 55.50

    total = create_bill(item_name, quantity, price_per_unit)

    print("--------- BILL ---------")
    print(f"Item      : {item_name}")
    print(f"Quantity  : {quantity}")
    print(f"Unit price: {price_per_unit}")
    print(f"Total     : {total}")
    print("------------------------")
