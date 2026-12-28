"""
Question 16 (Medium)

Question: Ask for birth year and estimate age using the current year.

Solution for Python Logic-Building Question Bank
"""


def estimate_age(birth_year, current_year):
    """Return the estimated age given birth year and current year."""
    return current_year - birth_year


def interactive():
    """Interactive version: reads birth year from the user."""
    birth_year = int(input("Enter your birth year: "))
    current_year = 2026  # today's year per environment
    print(f"Estimated age = {estimate_age(birth_year, current_year)}")


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        birth_year = 2000
        current_year = 2026
        print(f"Birth year   : {birth_year}")
        print(f"Current year : {current_year}")
        print(f"Estimated age: {estimate_age(birth_year, current_year)} years")
