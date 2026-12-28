"""
Question 172 (Easy): Display hidden letters as underscores and reveal correct
guesses.

Solution for Python Logic-Building Question Bank
"""


def display(word, guessed):
    """Show letters that have been guessed, underscores otherwise."""
    return " ".join(ch if ch in guessed else "_" for ch in word)


def process_guess(word, guessed, letter):
    """Add a letter to the guessed set (simple, no validation yet)."""
    guessed.add(letter)
    return guessed


if __name__ == "__main__":
    word = "python"
    guessed = set()
    print("Start:", display(word, guessed))
    process_guess(word, guessed, "p")
    print("Guess p ->", display(word, guessed))
    process_guess(word, guessed, "y")
    print("Guess y ->", display(word, guessed))
    process_guess(word, guessed, "z")  # wrong letter, shown as underscore
    print("Guess z ->", display(word, guessed))
