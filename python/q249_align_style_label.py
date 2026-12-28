"""
Question 249 (Medium)
Align and style a label.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aligned and Styled Label")
        self.resize(400, 200)

        # Alignment is set with setAlignment using Qt.Align* flags.
        label = QLabel("Centered, styled text")
        label.setAlignment(Qt.AlignCenter)

        # Styling is done with Qt Style Sheets (CSS-like).
        label.setStyleSheet(
            "font-size: 22px;"
            "font-weight: bold;"
            "color: darkblue;"
            "background-color: lightyellow;"
            "border: 2px solid gray;"
            "border-radius: 8px;"
            "padding: 10px;"
        )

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
