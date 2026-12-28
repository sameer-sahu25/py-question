"""
Question 251 (Medium)
Scale an image to fit a label while preserving its aspect ratio.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import os
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

IMAGE_PATH = os.path.join(os.path.dirname(__file__), "sample.png")

TARGET_WIDTH = 300
TARGET_HEIGHT = 200


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Scaled Image (Aspect Ratio Preserved)")
        self.resize(400, 300)

        label = QLabel()
        pixmap = QPixmap(IMAGE_PATH)
        # KeepAspectRatio guarantees the image is not distorted.
        scaled = pixmap.scaled(
            TARGET_WIDTH,
            TARGET_HEIGHT,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )
        label.setPixmap(scaled)
        label.setAlignment(Qt.AlignCenter)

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
