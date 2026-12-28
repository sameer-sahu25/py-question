"""
Question 147 (Medium)
Generate pairs from two lists using nested comprehensions.
Solution for Python Logic-Building Question Bank
"""

if __name__ == "__main__":
    # Non-interactive demo
    colors = ["red", "green"]
    sizes = ["S", "M", "L"]

    # Nested comprehension: outer loop over colors, inner loop over sizes
    pairs = [(color, size) for color in colors for size in sizes]
    print(f"Colors: {colors}")
    print(f"Sizes : {sizes}")
    print("Pairs:")
    for pair in pairs:
        print(f"  {pair}")
