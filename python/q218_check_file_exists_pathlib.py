"""
Question 218 - Easy
Q: Check whether a text file exists using pathlib.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

# Use an example file inside the python folder so the demo is self-contained.
DEMO_FILE = Path(__file__).parent / "data" / "q218_example.txt"


def ensure_demo_file():
    """Create the example file if it is missing."""
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DEMO_FILE.exists():
        DEMO_FILE.write_text("Hello from the pathlib demo.\n", encoding="utf-8")


def file_exists(path):
    """Return True if the given path is an existing file."""
    return Path(path).is_file()


if __name__ == "__main__":
    ensure_demo_file()

    print(f"Checking: {DEMO_FILE}")
    print("File exists:", file_exists(DEMO_FILE))

    missing = DEMO_FILE.parent / "does_not_exist.txt"
    print(f"Checking: {missing}")
    print("File exists:", file_exists(missing))
