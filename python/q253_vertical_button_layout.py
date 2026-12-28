"""
Question 253 (Easy)
Arrange three buttons vertically using QVBoxLayout.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vertical Button Layout")
        self.resize(300, 220)

        layout = QVBoxLayout()
        # QVBoxLayout stacks widgets top to bottom.
        for name in ("Button 1", "Button 2", "Button 3"):
            layout.addWidget(QPushButton(name))

        self.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
