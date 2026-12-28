"""
Question 48 - Medium
Replace every space with a hyphen and count the words.

Solution for Python Logic-Building Question Bank
"""


def replace_spaces_and_count(sentence):
    """Return (hyphenated_sentence, word_count).

    Every single space becomes a hyphen; the word count uses split().
    """
    hyphenated = sentence.replace(" ", "-")
    word_count = len(sentence.split())
    return hyphenated, word_count


def run_interactive():
    """Ask for a sentence and print the hyphenated version and word count."""
    sentence = input("Enter a sentence: ")
    hyphenated, word_count = replace_spaces_and_count(sentence)
    print("Hyphenated:", hyphenated)
    print("Word count:", word_count)


if __name__ == "__main__":
    # Non-interactive demo.
    print("Replace spaces and count words demo")
    for sentence in ("hello world", "python is fun to learn", "single"):
        hyphenated, count = replace_spaces_and_count(sentence)
        print(f"{sentence!r} -> {hyphenated!r} ({count} words)")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
