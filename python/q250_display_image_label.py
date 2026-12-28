"""
Question 250 (Easy)
Display a local image using QLabel and QPixmap.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import os
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtGui import QPixmap


# Path to a local image, resolved relative to this script.
IMAGE_PATH = os.path.join(os.path.dirname(__file__), "sample.png")


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Display Local Image")
        self.resize(400, 300)

        label = QLabel()
        pixmap = QPixmap(IMAGE_PATH)
        label.setPixmap(pixmap)  # QLabel can show a QPixmap directly

        layout = QVBoxLayout()
        layout.addWidget(label)
        self.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
