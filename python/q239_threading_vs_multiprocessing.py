"""
Question 239 - Important
Q: Explain the difference between threading and multiprocessing.
Solution for Python Logic-Building Question Bank
"""

import multiprocessing
import threading


def explain():
    lines = [
        "THREADING vs MULTIPROCESSING",
        "=" * 60,
        "",
        "THREADING (threading module)",
        "  - Multiple threads share ONE process and the same memory space.",
        "  - Lightweight: fast to create, low memory overhead.",
        "  - Best for I/O-bound tasks (network, disk, waiting).",
        "  - In CPython, the GIL means only one thread runs Python",
        "    bytecode at a time, so CPU-bound work does NOT speed up.",
        "  - Data sharing is easy (same variables) but needs locks to",
        "    avoid race conditions.",
        "",
        "MULTIPROCESSING (multiprocessing module)",
        "  - Multiple separate processes, each with its own memory.",
        "  - Heavier: more memory and startup cost.",
        "  - Best for CPU-bound tasks (number crunching, image work).",
        "  - No GIL limit: real parallelism across CPU cores.",
        "  - Data sharing requires pickling/inter-process channels",
        "    (Queue, Pipe, shared memory), which is slower.",
        "",
        "RULE OF THUMB",
        "  I/O-bound  -> threading (or asyncio).",
        "  CPU-bound  -> multiprocessing.",
        "=" * 60,
    ]
    print("\n".join(lines))


def worker(tag):
    """Runs in a thread or a process; must be top-level to be picklable."""
    print(f"  {tag} ran in pid={multiprocessing.current_process().pid}, "
          f"thread={threading.current_thread().name}")


def tiny_demo():
    """Show both APIs working on a trivial task."""
    print("\nTiny demo:")
    threading.Thread(target=worker, args=("thread",)).start()
    # A full process demo needs a top-level target and a __main__ guard
    # (both present here), because Windows uses the 'spawn' start method.
    proc = multiprocessing.Process(target=worker, args=("process",))
    proc.start()
    proc.join()


if __name__ == "__main__":
    explain()
    tiny_demo()
