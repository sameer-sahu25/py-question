"""
Question 33 - Easy
Convert pounds to kilograms.

Solution for Python Logic-Building Question Bank
"""

# 1 pound = 0.453592 kilograms
LB_TO_KG = 0.453592


def pounds_to_kg(pounds):
    """Return the weight in kilograms for a weight given in pounds."""
    return pounds * LB_TO_KG


def run_interactive():
    """Ask the user for a weight in pounds and print the conversion."""
    pounds = float(input("Enter weight in pounds: "))
    print(f"{pounds} pounds = {pounds_to_kg(pounds):.2f} kg")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Pounds to kilograms demo")
    for pounds in (1, 100, 165):
        print(f"{pounds} pounds = {pounds_to_kg(pounds):.2f} kg")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
