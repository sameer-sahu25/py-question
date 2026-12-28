"""
Question 219 - Medium
Q: Check whether a path is a file or directory.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q219_example.txt"


def describe_path(path):
    """Return a description of whether the path is a file, directory or other."""
    p = Path(path)
    if p.is_file():
        return "file"
    if p.is_dir():
        return "directory"
    return "does not exist"


if __name__ == "__main__":
    # Create an example file so the demo is self-contained.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DEMO_FILE.exists():
        DEMO_FILE.write_text("demo file\n", encoding="utf-8")

    targets = [DEMO_FILE, DEMO_FILE.parent, DEMO_FILE.parent / "missing.txt"]
    for target in targets:
        print(f"{target} -> {describe_path(target)}")
