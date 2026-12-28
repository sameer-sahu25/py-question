"""
Question 174 (Medium): Reject repeated or invalid guesses and detect win/loss
conditions.

Solution for Python Logic-Building Question Bank
"""


class Hangman:
    def __init__(self, word, max_attempts=6):
        self.word = word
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
        # Reject invalid (non single letter) or repeated guesses.
        if len(letter) != 1 or not letter.isalpha():
            print(f"Invalid guess: {letter!r}")
            return
        if letter in self.guessed:
            print(f"Already guessed: '{letter}'")
            return

        self.guessed.add(letter)
        if letter not in self.word:
            self.wrong += 1

    def display(self):
        return " ".join(ch if ch in self.guessed else "_" for ch in self.word)


if __name__ == "__main__":
    game = Hangman("cat", max_attempts=3)
    for letter in ["c", "c", "1", "a", "z", "z", "x", "t"]:
        game.guess(letter)
        print(f"Guess {letter!r}: {game.display()} "
              f"(remaining {game.remaining})")
        if game.won():
            print("Result: WON")
            break
        if game.lost():
            print("Result: LOST")
            break
