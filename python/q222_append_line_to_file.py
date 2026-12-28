"""
Question 222 - Easy
Q: Append a new line without deleting existing content.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q222_append.txt"


def append_line(path, text):
    """Append a single line to the file, keeping existing content."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    # Start fresh so the demo is repeatable.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text("Existing line 1\n", encoding="utf-8")

    append_line(DEMO_FILE, "Appended line 2")
    append_line(DEMO_FILE, "Appended line 3")

    print(f"Contents of {DEMO_FILE}:")
    print(DEMO_FILE.read_text(encoding="utf-8"))
