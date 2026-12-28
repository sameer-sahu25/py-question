"""
Question 226 - Easy
Q: Count the number of lines in a file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q226_lines.txt"


def count_lines(path):
    """Return the number of lines in the file."""
    p = Path(path)
    with p.open(encoding="utf-8") as f:
        return sum(1 for _ in f)


if __name__ == "__main__":
    # Create an example file so the demo is self-contained.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text(
        "alpha\nbeta\ngamma\ndelta\n", encoding="utf-8"
    )

    print(f"{DEMO_FILE} has {count_lines(DEMO_FILE)} lines.")
