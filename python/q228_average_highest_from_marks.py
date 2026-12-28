"""
Question 228 - Medium
Q: Read a marks file and calculate the average and highest score.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q228_marks.txt"


def average_and_highest(path):
    """Return (average, highest) of marks stored one per line."""
    p = Path(path)
    marks = [float(line) for line in p.read_text(encoding="utf-8").split() if line.strip()]
    if not marks:
        return 0.0, 0.0
    return sum(marks) / len(marks), max(marks)


if __name__ == "__main__":
    # Create an example marks file so the demo is self-contained.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text("78\n92\n65\n88\n55\n", encoding="utf-8")

    avg, high = average_and_highest(DEMO_FILE)
    print(f"Marks file: {DEMO_FILE}")
    print(f"Average score: {avg:.2f}")
    print(f"Highest score: {high:.0f}")
