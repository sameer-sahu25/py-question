"""
Question 275 (Easy)
Measure elapsed time using time.monotonic().

Solution for Python Logic-Building Question Bank

This example is a plain (non-GUI) demonstration.
"""

import time


def main():
    # time.monotonic() never goes backwards and is not affected by system
    # clock changes, so it is ideal for measuring durations.
    start = time.monotonic()

    # Do some work (here we just sleep to simulate it).
    time.sleep(1.5)

    end = time.monotonic()
    elapsed = end - start

    print(f"Elapsed time: {elapsed:.3f} seconds")

    # Format as HH:MM:SS style for readability.
    hours = int(elapsed // 3600)
    minutes = int((elapsed % 3600) // 60)
    seconds = elapsed % 60
    print(f"Formatted: {hours:02d}:{minutes:02d}:{int(seconds):02d}")


if __name__ == "__main__":
    main()
