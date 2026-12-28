"""
Question 276 (Medium)
Build a GUI stopwatch with start, pause and reset buttons.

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
    QHBoxLayout,
    QVBoxLayout,
)
from PyQt5.QtCore import QTimer, Qt


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GUI Stopwatch")
        self.resize(340, 200)

        self.label = QLabel("00:00:00")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 32px; font-weight: bold;")

        # Timing state.
        self.running = False
        self.start_time = 0.0        # reference point from time.monotonic()
        self.elapsed_before = 0.0    # accumulated while paused

        start_btn = QPushButton("Start")
        pause_btn = QPushButton("Pause")
        reset_btn = QPushButton("Reset")
        start_btn.clicked.connect(self.start)
        pause_btn.clicked.connect(self.pause)
        reset_btn.clicked.connect(self.reset)

        buttons = QHBoxLayout()
        buttons.addWidget(start_btn)
        buttons.addWidget(pause_btn)
        buttons.addWidget(reset_btn)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addLayout(buttons)
        self.setLayout(layout)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)
        self.timer.start(50)  # refresh display ~20 times per second

    def current_elapsed(self):
        if self.running:
            return self.elapsed_before + (time.monotonic() - self.start_time)
        return self.elapsed_before

    def start(self):
        if not self.running:
            self.start_time = time.monotonic()
            self.running = True

    def pause(self):
        if self.running:
            # Freeze the accumulated duration.
            self.elapsed_before = self.current_elapsed()
            self.running = False

    def reset(self):
        self.running = False
        self.elapsed_before = 0.0
        self.label.setText("00:00:00")

    def update_display(self):
        elapsed = self.current_elapsed()
        hours = int(elapsed // 3600)
        minutes = int((elapsed % 3600) // 60)
        seconds = int(elapsed % 60)
        self.label.setText(f"{hours:02d}:{minutes:02d}:{seconds:02d}")


def main():
    app = QApplication(sys.argv)
    window = Stopwatch()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
