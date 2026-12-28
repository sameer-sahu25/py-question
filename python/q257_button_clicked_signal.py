"""
Question 257 (Easy)
Create a button and connect clicked to a function.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Button Signal Connection")
        self.resize(320, 160)

        button = QPushButton("Click Me")
        # Connect the button's 'clicked' signal to a slot (function).
        button.clicked.connect(self.on_click)

        layout = QVBoxLayout()
        layout.addWidget(button)
        self.setLayout(layout)

    def on_click(self):
        print("Button was clicked!")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
