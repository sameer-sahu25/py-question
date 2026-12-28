"""
Question 277 (Medium)
Display elapsed time as HH:MM:SS without relying on timer tick counts for
accuracy.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
import time
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
)
from PyQt5.QtCore import QTimer, Qt


def format_hms(seconds):
    """Convert a float number of seconds to a HH:MM:SS string."""
    total = int(seconds)
    hours = total // 3600
    minutes = (total % 3600) // 60
    secs = total % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


class AccurateStopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Accurate Stopwatch (HH:MM:SS)")
        self.resize(340, 180)

        self.label = QLabel("00:00:00")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 34px; font-weight: bold;")

        self.start_time = time.monotonic()  # absolute reference, not a counter

        start_btn = QPushButton("Restart")
        start_btn.clicked.connect(self.restart)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(start_btn)
        self.setLayout(layout)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(100)  # display refresh only; NOT used for timing

    def restart(self):
        self.start_time = time.monotonic()

    def refresh(self):
        # Accuracy comes from the real clock difference, so a delayed or
        # missed timer tick never causes accumulated drift.
        elapsed = time.monotonic() - self.start_time
        self.label.setText(format_hms(elapsed))


def main():
    app = QApplication(sys.argv)
    window = AccurateStopwatch()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
