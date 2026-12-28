"""
Question 97 (Medium): Show correct answers for incorrect responses and calculate percentage.
Solution for Python Logic-Building Question Bank
"""

QUIZ = [
    ("What is 2 + 2?", "4"),
    ("What is the capital of France?", "paris"),
    ("What is 5 * 3?", "15"),
    ("Which keyword defines a function in Python?", "def"),
    ("What is the square root of 16?", "4"),
]


def run_quiz(answers):
    """Return score, percentage and the list of corrections for wrong answers."""
    score = 0
    corrections = []
    for index, (question, correct) in enumerate(QUIZ, start=1):
        response = answers[index - 1]
        if response.strip().lower() == correct.lower():
            score += 1
        else:
            corrections.append((question, response, correct))
    percentage = (score / len(QUIZ)) * 100
    return score, percentage, corrections


if __name__ == "__main__":
    sample_answers = ["4", "london", "15", "function", "4"]
    score, percentage, corrections = run_quiz(sample_answers)

    print("=== Results ===")
    print(f"Score: {score}/{len(QUIZ)}")
    print(f"Percentage: {percentage:.2f}%")

    if corrections:
        print("\nCorrect answers for incorrect responses:")
        for question, given, correct in corrections:
            print(f"  Q: {question}")
            print(f"     Your answer   : {given}")
            print(f"     Correct answer: {correct}")
    else:
        print("\nAll answers correct!")
