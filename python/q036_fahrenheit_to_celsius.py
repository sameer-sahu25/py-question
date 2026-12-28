"""
Question 36 - Easy
Convert Fahrenheit to Celsius.

Solution for Python Logic-Building Question Bank
"""


def fahrenheit_to_celsius(fahrenheit):
    """Return the temperature in Celsius for a Fahrenheit input."""
    return (fahrenheit - 32) * 5 / 9


def run_interactive():
    """Ask the user for a Fahrenheit temperature and print the conversion."""
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    print(f"{fahrenheit} F = {fahrenheit_to_celsius(fahrenheit):.2f} C")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Fahrenheit to Celsius demo")
    for fahrenheit in (32, 77, 212):
        print(f"{fahrenheit} F = {fahrenheit_to_celsius(fahrenheit):.2f} C")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
