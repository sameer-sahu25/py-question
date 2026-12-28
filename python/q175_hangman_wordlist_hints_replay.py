"""
Question 175 (Medium): Add a word list, hints and replay option.

Solution for Python Logic-Building Question Bank
"""

import random

# Word -> hint mapping used for the game.
WORD_LIST = {
    "python": "A popular programming language",
    "banana": "A yellow fruit",
    "guitar": "A stringed musical instrument",
    "planet": "Orbits a star",
}


class Hangman:
    def __init__(self, word, hint, max_attempts=6):
        self.word = word
        self.hint = hint
        self.guessed = set()
        self.max_attempts = max_attempts
        self.wrong = 0

    @property
    def remaining(self):
        return self.max_attempts - self.wrong

    def won(self):
        return all(ch in self.guessed for ch in self.word)

    def lost(self):
        return self.wrong >= self.max_attempts

    def guess(self, letter):
        letter = letter.lower()
        if len(letter) != 1 or not letter.isalpha() or letter in self.guessed:
            return
        self.guessed.add(letter)
        if letter not in self.word:
            self.wrong += 1

    def display(self):
        return " ".join(ch if ch in self.guessed else "_" for ch in self.word)


def play_once(word, hint, guesses):
    print(f"\nHint: {hint}")
    game = Hangman(word, hint)
    for letter in guesses:
        game.guess(letter)
        print(f"  Guess {letter!r}: {game.display()} "
              f"(remaining {game.remaining})")
        if game.won():
            print("  Result: WON")
            return
        if game.lost():
            print("  Result: LOST")
            return
    print("  Result: ran out of guesses")


if __name__ == "__main__":
    random.seed(0)  # reproducible demo
    words = list(WORD_LIST.items())
    # Two "replay" rounds using scripted guesses.
    for _ in range(2):
        word, hint = random.choice(words)
        # Feed every unique letter of the word so the demo wins.
        play_once(word, hint, list(dict.fromkeys(word)))
