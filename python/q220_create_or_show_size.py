"""
Question 220 - Medium
Q: If a file does not exist, create it; otherwise display its size.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q220_example.txt"


def create_or_report_size(path):
    """Create the file if missing, else print its size in bytes."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        p.write_text("New file created.\n", encoding="utf-8")
        print(f"Created new file: {p}")
    else:
        print(f"File already exists: {p} (size = {p.stat().st_size} bytes)")


if __name__ == "__main__":
    # First call may create the file, second call reports its size.
    create_or_report_size(DEMO_FILE)
    create_or_report_size(DEMO_FILE)
