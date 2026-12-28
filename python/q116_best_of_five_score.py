"""
Question 116 (Medium): Play best-of-five and maintain the score.
Solution for Python Logic-Building Question Bank
"""

import random

CHOICES = ["rock", "paper", "scissors"]


def decide(player, computer):
    """Return 'win', 'lose' or 'tie' for one round."""
    if player == computer:
        return "tie"
    wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    return "win" if wins[player] == computer else "lose"


def best_of_five(player_choices, seed=42):
    """Play up to 5 rounds; return final score (player, computer)."""
    rng = random.Random(seed)
    player_score = 0
    computer_score = 0

    for i, player_choice in enumerate(player_choices, start=1):
        computer_choice = rng.choice(CHOICES)
        result = decide(player_choice, computer_choice)
        if result == "win":
            player_score += 1
        elif result == "lose":
            computer_score += 1
        print(f"Round {i}: you={player_choice}, cpu={computer_choice} -> {result}")
        if player_score == 3 or computer_score == 3:
            break

    return player_score, computer_score


if __name__ == "__main__":
    choices = ["rock", "paper", "scissors", "scissors", "rock"]
    player_score, computer_score = best_of_five(choices, seed=42)
    print(f"\nFinal score -> You: {player_score}, Computer: {computer_score}")
    winner = "You" if player_score > computer_score else "Computer"
    print(f"Winner: {winner}")
