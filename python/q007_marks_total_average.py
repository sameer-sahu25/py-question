"""
Question 7 (Medium)

Question: Store marks in five subjects and calculate total and average.

Solution for Python Logic-Building Question Bank
"""


def marks_summary(marks):
    """Return the total and average of a list of subject marks."""
    total = sum(marks)
    average = total / len(marks)
    return total, average


if __name__ == "__main__":
    # Marks in five subjects
    marks = [85, 90, 78, 92, 88]

    total, average = marks_summary(marks)
    print("Marks          :", marks)
    print("Total marks    :", total)
    print("Average marks  :", average)
