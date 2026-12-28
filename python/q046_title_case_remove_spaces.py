"""
Question 46 - Easy
Convert a sentence to title case and remove extra spaces.

Solution for Python Logic-Building Question Bank
"""


def clean_title_case(sentence):
    """Collapse extra whitespace and convert the sentence to title case."""
    # split() with no arguments removes extra spaces between words.
    words = sentence.split()
    cleaned = " ".join(words)
    return cleaned.title()


def run_interactive():
    """Ask for a sentence and print the cleaned title-case version."""
    sentence = input("Enter a sentence: ")
    print("Cleaned:", clean_title_case(sentence))


if __name__ == "__main__":
    # Non-interactive demo with messy spacing.
    print("Title case demo")
    samples = [
        "  hello   world  ",
        "the quick  brown   fox",
        "PYTHON is   fun",
    ]
    for sentence in samples:
        print(f"{sentence!r} -> {clean_title_case(sentence)!r}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
