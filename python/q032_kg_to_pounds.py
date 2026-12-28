"""
Question 32 - Easy
Convert kilograms to pounds.

Solution for Python Logic-Building Question Bank
"""

# 1 kilogram = 2.20462 pounds
KG_TO_LB = 2.20462


def kg_to_pounds(kg):
    """Return the weight in pounds for a weight given in kilograms."""
    return kg * KG_TO_LB


def run_interactive():
    """Ask the user for a weight in kilograms and print the conversion."""
    kg = float(input("Enter weight in kilograms: "))
    print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Kilograms to pounds demo")
    for kg in (1, 50, 75.5):
        print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
