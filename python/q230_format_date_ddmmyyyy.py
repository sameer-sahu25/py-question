"""
Question 230 - Easy
Q: Format a date as DD-MM-YYYY.
Solution for Python Logic-Building Question Bank
"""

from datetime import date, datetime


def format_ddmmyyyy(value=None):
    """Return the given date (or today) formatted as DD-MM-YYYY."""
    if value is None:
        value = date.today()
    elif isinstance(value, str):
        value = datetime.strptime(value, "%Y-%m-%d").date()
    return value.strftime("%d-%m-%Y")


if __name__ == "__main__":
    print("Today formatted:", format_ddmmyyyy())
    print("Specific date:", format_ddmmyyyy(date(2026, 1, 5)))
    print("From string '2025-11-09':", format_ddmmyyyy("2025-11-09"))
