"""
Question 248 (Medium)
Update a label when a button is clicked.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
)
from PyQt5.QtCore import Qt


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update Label on Click")
        self.resize(350, 200)

        self.label = QLabel("Original text")
        self.label.setAlignment(Qt.AlignCenter)

        button = QPushButton("Click me")
        button.clicked.connect(self.update_label)  # connect signal -> slot

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(button)
        self.setLayout(layout)

    def update_label(self):
        # Slot called every time the button is clicked.
        self.label.setText("Label updated by button click!")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
