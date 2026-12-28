"""
Question 269 (Easy)
Change a button's background and text color using setStyleSheet().

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Styled Button")
        self.resize(300, 160)

        button = QPushButton("Styled Button")
        # setStyleSheet accepts CSS-like rules for widgets.
        button.setStyleSheet(
            "background-color: #4CAF50;"   # green background
            "color: white;"               # text color
            "font-size: 16px;"
            "padding: 10px;"
            "border: none;"
            "border-radius: 6px;"
        )

        layout = QVBoxLayout()
        layout.addWidget(button)
        self.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
