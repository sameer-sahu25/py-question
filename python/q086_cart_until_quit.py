"""
Question 86
Difficulty: Easy
Question: Add items to a cart until the user enters 'q'.
Solution for Python Logic-Building Question Bank
"""


def build_cart_interactive():
    """Interactive: keep asking for items until the user types 'q'."""
    cart = []
    while True:
        item = input("Enter an item (or 'q' to quit): ")
        if item.lower() == "q":
            break
        cart.append(item)
    print(f"Cart contents: {cart}")
    return cart


def build_cart_demo(items):
    """Non-interactive demo that simulates the entered items."""
    cart = []
    for item in items:
        if item.lower() == "q":
            break
        cart.append(item)
    print(f"Cart contents: {cart}")
    return cart


if __name__ == "__main__":
    print("--- Demo mode ---")
    build_cart_demo(["apple", "bread", "milk", "q", "ignored"])
    print("\n--- Interactive mode ---")
    # comment the next line out if you do not want live input
    build_cart_interactive()
