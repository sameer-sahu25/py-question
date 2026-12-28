"""
Question 227 - Medium
Q: Count words and characters in a text file.
Solution for Python Logic-Building Question Bank
"""

from pathlib import Path

DEMO_FILE = Path(__file__).parent / "data" / "q227_text.txt"


def count_words_and_chars(path):
    """Return (word_count, char_count) for the file.

    Characters are counted excluding newline characters.
    """
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    words = text.split()
    chars = len(text.replace("\n", "").replace("\r", ""))
    return len(words), chars


if __name__ == "__main__":
    # Create an example file so the demo is self-contained.
    DEMO_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEMO_FILE.write_text(
        "Python is fun and powerful.\nIt works with files easily.\n",
        encoding="utf-8",
    )

    word_count, char_count = count_words_and_chars(DEMO_FILE)
    print(f"File: {DEMO_FILE}")
    print("Word count:", word_count)
    print("Character count (excluding newlines):", char_count)
