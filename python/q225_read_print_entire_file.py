"""
Question 225 - Easy
Q: Read and print an entire text file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q225_read.txt"


def print_file(path):
    """Read the whole file and print it."""
    p = Path(path)
    content = p.read_text(encoding="utf-8")
    print(content, end="" if content.endswith("\n") else "\n")


if __name__ == "__main__":
    # Create an example file so the demo is self-contained.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text(
        "Line one\nLine two\nLine three\n", encoding="utf-8"
    )

    print(f"Contents of {DEMO_FILE}:")
    print("-" * 30)
    print_file(DEMO_FILE)
    print("-" * 30)
