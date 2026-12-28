"""
Question 258 (Medium)
Build a counter with increment and reset buttons.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
)
from PyQt5.QtCore import Qt


class CounterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Counter")
        self.resize(300, 180)

        self.count = 0

        self.label = QLabel("0")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 28px;")

        increment_btn = QPushButton("Increment")
        reset_btn = QPushButton("Reset")
        increment_btn.clicked.connect(self.increment)
        reset_btn.clicked.connect(self.reset)

        buttons = QHBoxLayout()
        buttons.addWidget(increment_btn)
        buttons.addWidget(reset_btn)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addLayout(buttons)
        self.setLayout(layout)

    def increment(self):
        self.count += 1
        self.label.setText(str(self.count))

    def reset(self):
        self.count = 0
        self.label.setText("0")


def main():
    app = QApplication(sys.argv)
    window = CounterApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
