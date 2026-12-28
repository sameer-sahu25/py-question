"""
Question 149 (Easy)
Convert a number from 1 to 7 into a weekday name.
Solution for Python Logic-Building Question Bank
"""


def weekday_name(number):
    """Return the weekday name for a number 1-7 (1 = Monday)."""
    match number:
        case 1:
            return "Monday"
        case 2:
            return "Tuesday"
        case 3:
            return "Wednesday"
        case 4:
            return "Thursday"
        case 5:
            return "Friday"
        case 6:
            return "Saturday"
        case 7:
            return "Sunday"
        case _:
            return "Invalid day number"


if __name__ == "__main__":
    # Non-interactive demo
    for number in range(1, 9):
        print(f"{number} -> {weekday_name(number)}")
