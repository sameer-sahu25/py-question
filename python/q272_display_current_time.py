"""
Question 272 (Easy)
Display the current time in a PyQt5 label.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTime, Qt


class ClockLabel(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Current Time")
        self.resize(300, 120)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 26px; font-weight: bold;")

        # QTime.currentTime() gives the current system time.
        self.label.setText(QTime.currentTime().toString("HH:mm:ss"))

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)


def main():
    app = QApplication(sys.argv)
    window = ClockLabel()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
