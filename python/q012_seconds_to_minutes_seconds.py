"""
Question 12 (Medium)

Question: Convert total seconds into whole minutes and remaining seconds.

Solution for Python Logic-Building Question Bank
"""


def convert_seconds(total_seconds):
    """Return (minutes, seconds) for a given total number of seconds."""
    minutes = total_seconds // 60  # whole minutes
    seconds = total_seconds % 60   # leftover seconds
    return minutes, seconds


if __name__ == "__main__":
    total_seconds = 367

    minutes, seconds = convert_seconds(total_seconds)
    print(f"Total seconds: {total_seconds}")
    print(f"Whole minutes: {minutes}")
    print(f"Remaining    : {seconds} seconds")
    print(f"Formatted    : {minutes} minutes and {seconds} seconds")
