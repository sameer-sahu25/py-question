"""
Question 73
Difficulty: Medium
Question: Build a seconds-based countdown timer using time.sleep().
Solution for Python Logic-Building Question Bank
"""
import time


def countdown_timer(seconds, delay=1, use_sleep=True):
    """Count down from `seconds` to 0.

    use_sleep=False gives a fast demo without real waiting.
    """
    for remaining in range(seconds, -1, -1):
        print(f"Time left: {remaining} second(s)")
        if use_sleep and remaining > 0:
            time.sleep(delay)
    print("Time's up!")


if __name__ == "__main__":
    print("--- Fast demo (no waiting) ---")
    countdown_timer(5, use_sleep=False)

    print("\n--- Real timer (short) ---")
    countdown_timer(3, delay=1, use_sleep=True)
