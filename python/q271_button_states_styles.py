"""
Question 271 (Medium)
Apply different styles to normal, hover and pressed button states.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Button States Styling")
        self.resize(320, 200)

        button = QPushButton("Hover / Press Me")
        # Pseudo-states: :hover, :pressed, :disabled define interactions.
        button.setStyleSheet(
            "QPushButton {"
            "  background-color: #e0e0e0;"   # normal
            "  color: #222222;"
            "  padding: 12px;"
            "  border: 2px solid #999999;"
            "  border-radius: 8px;"
            "}"
            "QPushButton:hover {"
            "  background-color: #b3d4fc;"   # on hover
            "  border-color: #2196F3;"
            "}"
            "QPushButton:pressed {"
            "  background-color: #1976D2;"   # while pressed
            "  color: white;"
            "}"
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
