"""
Question 229 - Easy
Q: Display today's date and current time.
Solution for Python Logic-Building Question Bank
"""

from datetime import datetime


def today_and_now():
    """Return (date_string, time_string) for the current moment."""
    now = datetime.now()
    return now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")


if __name__ == "__main__":
    date_str, time_str = today_and_now()
    print("Today's date:", date_str)
    print("Current time:", time_str)
