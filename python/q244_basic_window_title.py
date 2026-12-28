"""
Question 244 (Easy)
Create a basic application window with a title.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        # Set the text shown in the window title bar.
        self.setWindowTitle("My First PyQt5 App")
        self.resize(400, 300)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
