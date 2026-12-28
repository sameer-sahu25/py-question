"""
Question 252 (Medium)
Handle an invalid or missing image path.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import os
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt


def load_pixmap(path):
    """Return a QPixmap if the file exists and loads, else None."""
    if not path or not os.path.isfile(path):
        return None
    pixmap = QPixmap(path)
    if pixmap.isNull():  # file exists but is not a valid image
        return None
    return pixmap


class MainWindow(QWidget):
    def __init__(self, image_path):
        super().__init__()
        self.setWindowTitle("Missing Image Handling")
        self.resize(400, 300)

        label = QLabel()
        label.setAlignment(Qt.AlignCenter)

        pixmap = load_pixmap(image_path)
        if pixmap is None:
            # Friendly fallback instead of a blank/broken widget.
            label.setText("Image could not be loaded.\nCheck the file path.")
            label.setStyleSheet("color: red; font-size: 16px;")
        else:
            label.setPixmap(pixmap.scaled(
                300, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        layout = QVBoxLayout()
        layout.addWidget(label)
        self.setLayout(layout)


def main():
    # Deliberately point at a file that does not exist to show handling.
    missing = os.path.join(os.path.dirname(__file__), "does_not_exist.png")
    app = QApplication(sys.argv)
    window = MainWindow(missing)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
