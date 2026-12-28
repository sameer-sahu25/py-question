"""
Question 58 - Medium
Display percentages and floating-point values with controlled precision.

Solution for Python Logic-Building Question Bank
"""


def format_percent(fraction, decimals=1):
    """Format a fraction (0-1) as a percentage string with set decimals."""
    return f"{fraction * 100:.{decimals}f}%"


def format_float(value, decimals=3):
    """Format a floating-point value with a controlled number of decimals."""
    return f"{value:.{decimals}f}"


def run_interactive():
    """Ask for a fraction and value, then print them with controlled precision."""
    fraction = float(input("Enter a fraction (e.g. 0.756): "))
    value = float(input("Enter a floating-point value: "))
    print("Percentage:", format_percent(fraction, 2))
    print("Rounded value:", format_float(value, 3))


if __name__ == "__main__":
    # Non-interactive demo showing different precision levels.
    print("Precision formatting demo")
    print("0.756 as 1 dp ->", format_percent(0.756, 1))
    print("0.756 as 2 dp ->", format_percent(0.756, 2))
    print("pi value 3.14159265 (2 dp) ->", format_float(3.14159265, 2))
    print("pi value 3.14159265 (4 dp) ->", format_float(3.14159265, 4))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
