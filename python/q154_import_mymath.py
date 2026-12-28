"""
Question 154 (Medium)
Create your own module containing arithmetic functions and import it into another file.
Solution for Python Logic-Building Question Bank

This file imports the custom module q154_mymath_module.py to demonstrate
how to reuse functions defined in a separate module.
"""

import q154_mymath_module as mymath


if __name__ == "__main__":
    # Non-interactive demo
    a, b = 12, 4
    print(f"Using custom module 'q154_mymath_module'")
    print(f"add({a}, {b})      = {mymath.add(a, b)}")
    print(f"subtract({a}, {b}) = {mymath.subtract(a, b)}")
    print(f"multiply({a}, {b}) = {mymath.multiply(a, b)}")
    print(f"divide({a}, {b})   = {mymath.divide(a, b)}")
