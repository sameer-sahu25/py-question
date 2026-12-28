"""
Question 238 - Medium
Q: Use a Lock to protect a shared counter from concurrent updates.
Solution for Python Logic-Building Question Bank
"""

import threading

ITERATIONS = 200000
counter = 0
lock = threading.Lock()


def increment_locked():
    """Safely increment the shared counter using a Lock."""
    global counter
    for _ in range(ITERATIONS):
        with lock:
            counter += 1


if __name__ == "__main__":
    counter = 0
    threads = [threading.Thread(target=increment_locked) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    expected = ITERATIONS * 2
    print(f"Expected counter: {expected}")
    print(f"Actual counter  : {counter}")
    print("Match:", counter == expected,
          "(a Lock prevents lost updates from race conditions)")
