"""
Question 15 (Medium)

Question: Ask for product price and quantity, then print the total bill.

Solution for Python Logic-Building Question Bank
"""


def total_bill(price, quantity):
    """Return the total bill amount."""
    return price * quantity


def interactive():
    """Interactive version: reads price and quantity from the user."""
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))
    print(f"Total bill = {total_bill(price, quantity)}")


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        price = 120.0
        quantity = 3
        print(f"Product price : {price}")
        print(f"Quantity      : {quantity}")
        print(f"Total bill    : {total_bill(price, quantity)}")
