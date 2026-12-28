"""
Question 35 - Easy
Convert Celsius to Fahrenheit.

Solution for Python Logic-Building Question Bank
"""


def celsius_to_fahrenheit(celsius):
    """Return the temperature in Fahrenheit for a Celsius input."""
    return (celsius * 9 / 5) + 32


def run_interactive():
    """Ask the user for a Celsius temperature and print the conversion."""
    celsius = float(input("Enter temperature in Celsius: "))
    print(f"{celsius} C = {celsius_to_fahrenheit(celsius):.2f} F")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Celsius to Fahrenheit demo")
    for celsius in (0, 25, 100):
        print(f"{celsius} C = {celsius_to_fahrenheit(celsius):.2f} F")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
