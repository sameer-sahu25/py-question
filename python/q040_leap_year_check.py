"""
Question 40 - Medium
Check whether a year is a leap year using logical conditions.

Solution for Python Logic-Building Question Bank
"""


def is_leap_year(year):
    """A year is a leap year if divisible by 4, except centuries
    unless they are divisible by 400."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def run_interactive():
    """Ask for a year and report whether it is a leap year."""
    year = int(input("Enter a year: "))
    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")


if __name__ == "__main__":
    # Non-interactive demo covering leap, non-leap and century rules.
    print("Leap year demo")
    for year in (2020, 2021, 1900, 2000, 2024):
        print(f"{year}: {is_leap_year(year)}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
