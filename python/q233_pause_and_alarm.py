"""
Question 233 - Easy
Q: Pause a program for a specified number of seconds and display an alarm message.
Solution for Python Logic-Building Question Bank
"""

import time


def alarm(seconds, message="ALARM! Time is up."):
    """Pause for `seconds` then print the alarm message."""
    print(f"Waiting {seconds} second(s)...")
    time.sleep(seconds)
    print(message)
    return message


if __name__ == "__main__":
    # Demo mode uses a short sleep (2 seconds) to keep it quick.
    alarm(2)

    # A longer real-world value could be used interactively:
    # alarm(float(input("Enter seconds to wait: ")))
