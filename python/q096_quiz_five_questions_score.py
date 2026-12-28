"""
Question 96 (Easy): Create a quiz with five questions and calculate the score.
Solution for Python Logic-Building Question Bank
"""

QUIZ = [
    ("What is 2 + 2?", "4"),
    ("What is the capital of France?", "paris"),
    ("What is 5 * 3?", "15"),
    ("Which keyword defines a function in Python?", "def"),
    ("What is the square root of 16?", "4"),
]


def run_quiz(answers=None):
    """Run the quiz. If answers is None, ask the user; else use provided answers."""
    score = 0
    for index, (question, correct) in enumerate(QUIZ, start=1):
        if answers is None:
            response = input(f"Q{index}. {question} ")
        else:
            response = answers[index - 1]
            print(f"Q{index}. {question} -> {response}")
        if response.strip().lower() == correct.lower():
            score += 1
    return score


if __name__ == "__main__":
    print("=== Quiz Demo (fixed answers) ===")
    sample_answers = ["4", "paris", "15", "def", "5"]
    score = run_quiz(sample_answers)
    print(f"\nScore: {score}/{len(QUIZ)}")
