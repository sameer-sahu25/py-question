"""
Question 236 - Easy
Q: Create two threads that run separate functions.
Solution for Python Logic-Building Question Bank
"""

import threading


def greet_a():
    for i in range(3):
        print(f"Thread A -> message {i + 1}")


def greet_b():
    for i in range(3):
        print(f"Thread B -> message {i + 1}")


if __name__ == "__main__":
    t1 = threading.Thread(target=greet_a, name="A")
    t2 = threading.Thread(target=greet_b, name="B")

    t1.start()
    t2.start()

    # Wait for both threads to finish before exiting.
    t1.join()
    t2.join()

    print("Both threads finished.")
