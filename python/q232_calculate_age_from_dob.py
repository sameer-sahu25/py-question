"""
Question 232 - Medium
Q: Calculate a person's age from their date of birth.
Solution for Python Logic-Building Question Bank
"""

from datetime import date, datetime


def parse_dob(value):
    """Accept a date object or an ISO 'YYYY-MM-DD' string."""
    if isinstance(value, date):
        return value
    return datetime.strptime(value, "%Y-%m-%d").date()


def calculate_age(dob, today=None):
    """Return age in years, accounting for whether the birthday has passed."""
    dob = parse_dob(dob)
    if today is None:
        today = date.today()
    years = today.year - dob.year
    # Subtract one if the birthday has not occurred yet this year.
    if (today.month, today.day) < (dob.month, dob.day):
        years -= 1
    return years


if __name__ == "__main__":
    reference = date(2026, 12, 29)  # fixed 'today' for a stable demo
    print("DOB 2000-06-15 ->", calculate_age("2000-06-15", reference))
    print("DOB 2000-12-31 ->", calculate_age("2000-12-31", reference))
    print("DOB 1995-12-29 ->", calculate_age("1995-12-29", reference))
    print("Using real today for 2010-01-01 ->", calculate_age("2010-01-01"))
