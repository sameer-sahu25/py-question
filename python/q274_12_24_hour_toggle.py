"""
Question 274 (Medium)
Add a 12-hour/24-hour display toggle.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QCheckBox,
    QVBoxLayout,
)
from PyQt5.QtCore import QTimer, QTime, Qt


class ToggleClock(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("12/24 Hour Clock")
        self.resize(320, 160)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 28px; font-weight: bold;")

        self.use_24h = QCheckBox("Use 24-hour format")
        self.use_24h.setChecked(True)
        self.use_24h.stateChanged.connect(self.update_time)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.use_24h)
        self.setLayout(layout)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        time = QTime.currentTime()
        # 'HH' -> 24-hour, 'hh' -> 12-hour, 'AP' -> AM/PM marker.
        fmt = "HH:mm:ss" if self.use_24h.isChecked() else "hh:mm:ss AP"
        self.label.setText(time.toString(fmt))


def main():
    app = QApplication(sys.argv)
    window = ToggleClock()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
