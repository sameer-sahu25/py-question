"""
Question 98 (Medium): Add multiple-choice options, input validation and a replay option.
Solution for Python Logic-Building Question Bank
"""

QUIZ = [
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "b",
    },
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Rome"],
        "answer": "c",
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["func", "define", "def", "lambda"],
        "answer": "c",
    },
]


def ask_question(item, response=None):
    """Ask a single MCQ. Validate the response unless it is provided directly."""
    print(item["question"])
    for i, option in enumerate(item["options"]):
        print(f"  {chr(97 + i)}) {option}")

    while True:
        if response is None:
            user = input("Your answer (a/b/c/d): ").strip().lower()
        else:
            user = response
            print(f"Your answer (a/b/c/d): {user}")

        if user in [chr(97 + i) for i in range(len(item["options"]))]:
            return user == item["answer"]
        print("Invalid input. Please choose a valid option.")


def play(answers=None):
    """Play one round of the quiz."""
    score = 0
    for index, item in enumerate(QUIZ):
        print(f"\nQ{index + 1}.")
        answer = None if answers is None else answers[index]
        if ask_question(item, answer):
            score += 1
    return score


if __name__ == "__main__":
    print("=== MCQ Quiz Demo (fixed answers) ===")
    fixed = ["b", "c", "a"]
    score = play(fixed)
    print(f"\nScore: {score}/{len(QUIZ)}")
    print("Replay option available when running interactively (answers=None).")
