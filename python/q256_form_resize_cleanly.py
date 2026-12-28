"""
Question 256 (Medium)
Make a form resize cleanly with its window.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QFormLayout,
)


class ResizableForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Resizable Form")
        self.resize(360, 220)

        # QFormLayout automatically keeps labels and fields aligned,
        # and stretches cleanly when the window is resized.
        form = QFormLayout()
        form.addRow("First name:", QLineEdit())
        form.addRow("Last name:", QLineEdit())
        form.addRow("Email:", QLineEdit())
        form.addRow("City:", QLineEdit())

        outer = QVBoxLayout()
        outer.addWidget(QLabel("Enter your details below:"))
        outer.addLayout(form)
        self.setLayout(outer)

        # Layouts handle resizing automatically; no manual coordinate math.
        self.setMinimumSize(300, 180)


def main():
    app = QApplication(sys.argv)
    window = ResizableForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
