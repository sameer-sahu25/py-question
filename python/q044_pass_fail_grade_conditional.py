"""
Question 44 - Medium
Assign pass/fail and then a grade using readable conditional expressions.

Solution for Python Logic-Building Question Bank
"""


def result_and_grade(marks):
    """Return (result, grade) using conditional expressions.

    Pass mark is 40. Grades: A >= 90, B >= 75, C >= 60, D >= 40, else F.
    """
    result = "Pass" if marks >= 40 else "Fail"
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"
    return result, grade


def run_interactive():
    """Ask for marks and print the result and grade."""
    marks = float(input("Enter marks (0-100): "))
    result, grade = result_and_grade(marks)
    print(f"Result: {result}, Grade: {grade}")


if __name__ == "__main__":
    # Non-interactive demo across the grade boundaries.
    print("Result and grade demo")
    for marks in (95, 80, 65, 45, 30):
        result, grade = result_and_grade(marks)
        print(f"{marks} -> {result}, Grade {grade}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
