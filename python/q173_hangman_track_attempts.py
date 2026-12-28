"""
Question 173 (Medium): Track incorrect guesses and remaining attempts.

Solution for Python Logic-Building Question Bank
"""


class Hangman:
    def __init__(self, word, max_attempts=6):
        self.word = word
        self.guessed = set()      # letters the player has tried
        self.max_attempts = max_attempts
        self.wrong = 0            # count of incorrect guesses

    @property
    def remaining(self):
        return self.max_attempts - self.wrong

    def guess(self, letter):
        self.guessed.add(letter)
        if letter not in self.word:
            self.wrong += 1
            print(f"'{letter}' is wrong. Remaining attempts: {self.remaining}")
        else:
            print(f"'{letter}' is correct!")

    def display(self):
        return " ".join(ch if ch in self.guessed else "_" for ch in self.word)


if __name__ == "__main__":
    game = Hangman("python", max_attempts=6)
    for letter in ["p", "x", "y", "q", "t"]:
        game.guess(letter)
        print("  Word:", game.display(), "| wrong:", game.wrong,
              "| remaining:", game.remaining)
