"""
Question 117 (Medium): Validate input, handle ties and ask whether to replay.
Solution for Python Logic-Building Question Bank
"""

import random

CHOICES = ["rock", "paper", "scissors"]


def normalize(choice):
    """Validate and normalize a player's input. Return None if invalid."""
    choice = choice.strip().lower()
    return choice if choice in CHOICES else None


def compare(player, computer):
    """Return 'win', 'lose' or 'tie'."""
    if player == computer:
        return "tie"
    wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    return "win" if wins[player] == computer else "lose"


def parse_replay(reply):
    """Return True if the player wants to replay."""
    return reply.strip().lower() in ("y", "yes")


if __name__ == "__main__":
    rng = random.Random(5)

    # Demo: one full cycle with a fixed (possibly invalid) input and replay answer
    raw_inputs = ["dragon", "rock"]  # first invalid, second valid
    player_choice = None
    for raw in raw_inputs:
        player_choice = normalize(raw)
        if player_choice is None:
            print(f"Invalid choice: {raw!r}. Please choose rock, paper or scissors.")
        else:
            break

    computer_choice = rng.choice(CHOICES)
    print(f"You chose: {player_choice}, Computer chose: {computer_choice}")
    result = compare(player_choice, computer_choice)
    print(f"Result: {result.upper()}")

    replay_answer = "y"
    print(f"Play again? -> {replay_answer}")
    print("Replaying...", parse_replay(replay_answer))
