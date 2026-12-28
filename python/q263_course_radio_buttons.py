"""
Question 263 (Easy)
Create three radio buttons for course selection.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QRadioButton,
    QLabel,
    QVBoxLayout,
)


class CourseSelector(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Course Selection")
        self.resize(320, 200)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Select a course:"))

        for course in ("Python", "Java", "C++"):
            layout.addWidget(QRadioButton(course))

        self.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = CourseSelector()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
