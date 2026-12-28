"""
Question 74
Difficulty: Medium
Question: Convert a user-entered number of seconds into HH:MM:SS and count down.
Solution for Python Logic-Building Question Bank
"""
import time


def format_hms(total_seconds):
    """Convert total seconds into a HH:MM:SS formatted string."""
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def countdown_hms(total_seconds, delay=1, use_sleep=True):
    """Display the remaining time in HH:MM:SS and count down to zero."""
    for remaining in range(total_seconds, -1, -1):
        print(format_hms(remaining), end="\r" if use_sleep else "\n")
        if use_sleep and remaining > 0:
            time.sleep(delay)
    print("\nTime's up!" if use_sleep else "Time's up!")


if __name__ == "__main__":
    demo_seconds = 3661  # 1 hour, 1 minute, 1 second
    print(f"{demo_seconds} seconds -> {format_hms(demo_seconds)}\n")

    print("--- Fast demo (no waiting) ---")
    countdown_hms(5, use_sleep=False)
