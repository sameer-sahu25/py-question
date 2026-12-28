"""
Question 247 (Easy)
Display a text label in a window.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Text Label Example")
        self.resize(400, 200)

        # Create a label showing some text.
        label = QLabel("Hello, this is a text label!", self)
        label.setAlignment(Qt.AlignCenter)
        label.move(60, 80)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
