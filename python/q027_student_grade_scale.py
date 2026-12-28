"""
Question 27 (Medium)

Question: Calculate a student's grade using marks and a grading scale.

Solution for Python Logic-Building Question Bank
"""


def calculate_grade(marks):
    """Return a letter grade based on the marks (0-100).

    Grading scale:
      >= 90 -> A
      >= 80 -> B
      >= 70 -> C
      >= 60 -> D
      >= 40 -> E
      else  -> F (Fail)
    """
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    if marks >= 60:
        return "D"
    if marks >= 40:
        return "E"
    return "F"


if __name__ == "__main__":
    samples = [95, 83, 72, 65, 45, 30]
    print("Grading scale: A>=90, B>=80, C>=70, D>=60, E>=40, F<40")
    print("-" * 45)
    for marks in samples:
        print(f"Marks: {marks:>3}  ->  Grade: {calculate_grade(marks)}")
