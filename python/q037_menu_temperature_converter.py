"""
Question 37 - Medium
Build a menu-driven temperature converter supporting Celsius, Fahrenheit and Kelvin.

Solution for Python Logic-Building Question Bank
"""

def to_celsius(value, unit):
    """Convert any supported unit to Celsius."""
    if unit == "C":
        return value
    elif unit == "F":
        return (value - 32) * 5 / 9
    elif unit == "K":
        return value - 273.15
    return None


def to_fahrenheit(value, unit):
    """Convert any supported unit to Fahrenheit."""
    celsius = to_celsius(value, unit)
    if celsius is None:
        return None
    return (celsius * 9 / 5) + 32


def to_kelvin(value, unit):
    """Convert any supported unit to Kelvin."""
    celsius = to_celsius(value, unit)
    if celsius is None:
        return None
    return celsius + 273.15


def convert(value, from_unit, to_unit):
    """Convert a value between C, F and K units.

    Returns the converted value or an error string for invalid units.
    """
    from_unit = from_unit.upper()
    to_unit = to_unit.upper()
    valid = ("C", "F", "K")
    if from_unit not in valid or to_unit not in valid:
        return "Error: unit must be C, F or K"

    # Convert to Celsius first, then to the target unit.
    celsius = to_celsius(value, from_unit)
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return to_fahrenheit(value, from_unit)
    return to_kelvin(value, from_unit)


def run_interactive():
    """Menu-driven loop for temperature conversion."""
    while True:
        print("\nTemperature Converter")
        print("Units: C = Celsius, F = Fahrenheit, K = Kelvin")
        from_unit = input("Convert from (C/F/K) or 'exit': ").strip().upper()
        if from_unit == "EXIT":
            print("Goodbye!")
            break
        if from_unit not in ("C", "F", "K"):
            print("Invalid source unit.")
            continue
        to_unit = input("Convert to (C/F/K): ").strip().upper()
        value = float(input("Enter the temperature value: "))
        print("Result:", round(convert(value, from_unit, to_unit), 2))


if __name__ == "__main__":
    # Non-interactive demo.
    print("Temperature converter demo")
    print("0 C  -> F:", round(convert(0, "C", "F"), 2))
    print("32 F -> C:", round(convert(32, "F", "C"), 2))
    print("300 K -> C:", round(convert(300, "K", "C"), 2))
    print("Bad unit ->", convert(10, "X", "C"))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
