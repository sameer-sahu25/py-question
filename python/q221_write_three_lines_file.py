"""
Question 221 - Easy
Q: Write three lines into a text file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q221_lines.txt"


def write_three_lines(path, lines):
    """Write exactly three lines to the file (overwrites existing content)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


if __name__ == "__main__":
    write_three_lines(DEMO_FILE, ["First line", "Second line", "Third line"])

    print(f"Wrote to {DEMO_FILE}:")
    print(DEMO_FILE.read_text(encoding="utf-8"))
