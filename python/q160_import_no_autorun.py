"""
Question 160 (Medium)
Create a module with reusable functions and verify that importing it does not run the program automatically.
Solution for Python Logic-Building Question Bank

This file imports q160_reusable_module.py and proves that importing it does
NOT trigger the module's main block.
"""

import q160_reusable_module as reusable


if __name__ == "__main__":
    # If importing had run the module's program, we would see its
    # "[q160_reusable_module] Running as a standalone program." line above.
    print("Module imported successfully without running its main block.")
    print(f"Reusable module name: {reusable.__name__}")
    print("Using imported functions:")
    print(f"  area_of_rectangle(6, 7)      = {reusable.area_of_rectangle(6, 7)}")
    print(f"  area_of_circle(3)            = {reusable.area_of_circle(3):.2f}")
    print(f"  celsius_to_fahrenheit(37)    = {reusable.celsius_to_fahrenheit(37)}")
