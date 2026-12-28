"""
Question 167 (Medium): Add a balance, bet validation, payout rules and replay
option.

Solution for Python Logic-Building Question Bank
"""

import random

SYMBOLS = ["cherry", "lemon", "bell", "star", "seven"]


def spin():
    return [random.choice(SYMBOLS) for _ in range(3)]


def payout_multiplier(spin_result):
    """Payout rules: 3 of a kind -> 5x, 2 of a kind -> 2x, else 0."""
    unique = set(spin_result)
    if len(unique) == 1:
        return 5
    if len(unique) == 2:
        return 2
    return 0


def play_round(balance, bet):
    """Play one round. Returns the new balance."""
    if bet <= 0:
        print("Bet must be positive.")
        return balance
    if bet > balance:
        print("Bet exceeds balance.")
        return balance

    balance -= bet
    result = spin()
    multiplier = payout_multiplier(result)
    winnings = bet * multiplier
    balance += winnings
    print(f"Spin {result}: multiplier {multiplier}x, winnings {winnings}")
    print(f"New balance: {balance}")
    return balance


if __name__ == "__main__":
    random.seed(1)  # reproducible demo
    balance = 100
    # Non-interactive demo of several rounds.
    for bet in (10, -5, 200, 20, 0):
        print(f"\nBetting {bet}:")
        balance = play_round(balance, bet)
    print(f"\nFinal balance: {balance}")
