"""
Question 235 - Medium
Q: Validate time input and handle a target time that falls on the next day.
Solution for Python Logic-Building Question Bank
"""

from datetime import datetime, timedelta


def parse_time(text):
    """Validate an HH:MM(:SS) string and return a datetime.time.

    Raises ValueError with a clear message when the input is invalid.
    """
    for fmt in ("%H:%M:%S", "%H:%M"):
        try:
            return datetime.strptime(text, fmt).time()
        except ValueError:
            continue
    raise ValueError(f"'{text}' is not a valid time (use HH:MM or HH:MM:SS).")


def next_occurrence(target, now=None):
    """Return the next datetime matching `target`.

    If the target time has already passed today, it rolls over to tomorrow.
    """
    if now is None:
        now = datetime.now()
    candidate = now.replace(hour=target.hour, minute=target.minute,
                            second=target.second, microsecond=0)
    next_day = False
    if candidate <= now:
        candidate += timedelta(days=1)
        next_day = True
    return candidate, next_day


if __name__ == "__main__":
    now = datetime(2026, 12, 29, 14, 30, 0)

    for text in ["09:00", "23:45:30", "25:00", "abc"]:
        try:
            target = parse_time(text)
            when, rolled = next_occurrence(target, now)
            note = " (next day)" if rolled else " (today)"
            print(f"{text:>9} -> {when.strftime('%Y-%m-%d %H:%M:%S')}{note}")
        except ValueError as err:
            print(f"{text:>9} -> Error: {err}")
