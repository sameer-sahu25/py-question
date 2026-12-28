"""
Question 105 (Easy): Store menu items and prices in a dictionary and calculate one item's cost.
Solution for Python Logic-Building Question Bank
"""

MENU = {
    "Coffee": 3.50,
    "Sandwich": 5.00,
    "Cake": 4.25,
    "Juice": 2.75,
}


def cost_of_item(item, quantity=1):
    """Return the cost of a single menu item for a given quantity."""
    if item not in MENU:
        return f"'{item}' is not on the menu"
    return MENU[item] * quantity


if __name__ == "__main__":
    print("Menu:")
    for name, price in MENU.items():
        print(f"  {name}: ${price:.2f}")

    item = "Sandwich"
    print(f"\nCost of 1x {item}: ${cost_of_item(item):.2f}")
    print(f"Cost of 3x {item}: ${cost_of_item(item, 3):.2f}")
