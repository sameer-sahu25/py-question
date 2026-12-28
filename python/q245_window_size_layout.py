"""
Question 245 (Medium)
Set window size, title and a central layout.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sized Window with Layout")
        self.resize(500, 350)  # width, height

        # A central layout that organises child widgets vertically.
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Line 1: Application title is set"))
        layout.addWidget(QLabel("Line 2: Window size is 500 x 350"))
        layout.addWidget(QLabel("Line 3: A QVBoxLayout arranges the widgets"))

        self.setLayout(layout)  # attach the layout to the window


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
