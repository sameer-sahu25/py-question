"""
Question 231 - Medium
Q: Calculate the number of days between two dates.
Solution for Python Logic-Building Question Bank
"""

from datetime import date, datetime


def parse_date(value):
    """Accept a date object or an ISO 'YYYY-MM-DD' string."""
    if isinstance(value, date):
        return value
    return datetime.strptime(value, "%Y-%m-%d").date()


def days_between(start, end):
    """Return the absolute number of days between two dates."""
    return abs((parse_date(end) - parse_date(start)).days)


if __name__ == "__main__":
    print("Between 2026-01-01 and 2026-01-31:", days_between("2026-01-01", "2026-01-31"))
    print("Between 2025-12-25 and 2026-01-01:", days_between("2025-12-25", "2026-01-01"))
    print("Between today and 2030-01-01:",
          days_between(date.today(), "2030-01-01"))
