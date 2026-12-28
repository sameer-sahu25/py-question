"""
Question 224 - Medium
Q: Write a simple expense tracker that appends each expense to a file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q224_expenses.txt"


def add_expense(path, description, amount):
    """Append one expense as 'description,amount' to the file."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(f"{description},{amount:.2f}\n")


def total_expense(path):
    """Return the total of all recorded expenses."""
    p = Path(path)
    if not p.exists():
        return 0.0
    total = 0.0
    for line in p.read_text(encoding="utf-8").splitlines():
        _, amount = line.rsplit(",", 1)
        total += float(amount)
    return total


if __name__ == "__main__":
    # Start fresh so the demo is repeatable.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text("", encoding="utf-8")

    add_expense(DEMO_FILE, "Coffee", 3.50)
    add_expense(DEMO_FILE, "Lunch", 12.75)
    add_expense(DEMO_FILE, "Bus ticket", 2.25)

    print(f"Expenses saved to {DEMO_FILE}:")
    print(DEMO_FILE.read_text(encoding="utf-8"))
    print(f"Total spent: {total_expense(DEMO_FILE):.2f}")
