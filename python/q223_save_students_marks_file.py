"""
Question 223 - Medium
Q: Save student names and marks to a file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q223_students.txt"

STUDENTS = {
    "Alice": 88,
    "Bob": 74,
    "Charlie": 95,
}


def save_students(path, students):
    """Write each student as 'name,marks' on its own line."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        for name, marks in students.items():
            f.write(f"{name},{marks}\n")


if __name__ == "__main__":
    save_students(DEMO_FILE, STUDENTS)
    print(f"Saved students to {DEMO_FILE}:")
    print(DEMO_FILE.read_text(encoding="utf-8"))
