"""
Question 115 (Easy): Play one round against the computer.
Solution for Python Logic-Building Question Bank
"""

import random

CHOICES = ["rock", "paper", "scissors"]


def decide(player, computer):
    """Return the result of one Rock-Paper-Scissors round."""
    if player == computer:
        return "tie"
    wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    return "win" if wins[player] == computer else "lose"


def play_round(player_choice, seed=42):
    """Play one round with a computer choice determined by a fixed seed."""
    rng = random.Random(seed)
    computer_choice = rng.choice(CHOICES)
    result = decide(player_choice, computer_choice)
    return player_choice, computer_choice, result


if __name__ == "__main__":
    player, computer, result = play_round("rock", seed=42)
    print(f"You chose     : {player}")
    print(f"Computer chose: {computer}")
    print(f"Result        : {result.upper()}")
