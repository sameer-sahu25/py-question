"""
Question 34 - Medium
Build a menu-driven converter that accepts either unit and validates the choice.

Solution for Python Logic-Building Question Bank
"""

KG_TO_LB = 2.20462
LB_TO_KG = 0.453592


def convert(value, choice):
    """Convert between kilograms and pounds based on the menu choice.

    choice == "1" -> kilograms to pounds
    choice == "2" -> pounds to kilograms
    Returns the converted value or an error string for a bad choice.
    """
    if choice == "1":
        return value * KG_TO_LB
    elif choice == "2":
        return value * LB_TO_KG
    return "Error: invalid choice"


def run_interactive():
    """Menu-driven loop that validates the user's choice."""
    while True:
        print("\nWeight Converter")
        print("1. Kilograms to Pounds")
        print("2. Pounds to Kilograms")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "3":
            print("Goodbye!")
            break
        if choice not in ("1", "2"):
            print("Invalid choice. Please pick 1 or 2.")
            continue

        value = float(input("Enter the weight: "))
        print("Converted value:", round(convert(value, choice), 2))


if __name__ == "__main__":
    # Non-interactive demo showing both conversions and a bad choice.
    print("Weight converter demo")
    print("1 -> 10 kg to pounds:", round(convert(10, "1"), 2))
    print("2 -> 22 pounds to kg:", round(convert(22, "2"), 2))
    print("9 ->", convert(5, "9"))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
