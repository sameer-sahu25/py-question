"""
Question 273 (Medium)
Update the display every second using QTimer.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt


class LiveClock(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Live Clock (QTimer)")
        self.resize(300, 120)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 26px; font-weight: bold;")

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

        # QTimer fires its timeout signal repeatedly at a fixed interval.
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # 1000 ms == 1 second

        self.update_time()  # show a value immediately

    def update_time(self):
        self.label.setText(QTime.currentTime().toString("HH:mm:ss"))


def main():
    app = QApplication(sys.argv)
    window = LiveClock()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
