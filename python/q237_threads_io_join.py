"""
Question 237 - Medium
Q: Run multiple I/O-waiting tasks using threads and join them.
Solution for Python Logic-Building Question Bank
"""

import threading
import time

results = {}


def io_task(name, seconds):
    """Simulate an I/O-bound task that waits `seconds`."""
    print(f"[{name}] starting (will wait {seconds}s)")
    time.sleep(seconds)
    results[name] = f"{name} done after {seconds}s"
    print(f"[{name}] finished")


if __name__ == "__main__":
    tasks = [("download", 2), ("read_file", 1), ("api_call", 1)]

    threads = []
    start = time.time()

    for name, secs in tasks:
        t = threading.Thread(target=io_task, args=(name, secs))
        threads.append(t)
        t.start()

    # Join all threads so the program waits for every task.
    for t in threads:
        t.join()

    elapsed = time.time() - start
    print("\nAll tasks complete.")
    for key in sorted(results):
        print(" -", results[key])
    print(f"Total elapsed: {elapsed:.1f}s "
          f"(about the longest task, not the sum).")
