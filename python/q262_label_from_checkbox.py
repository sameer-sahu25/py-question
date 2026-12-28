"""
Question 262 (Medium)
Update a label based on checkbox state.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QCheckBox,
    QLabel,
    QVBoxLayout,
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Checkbox Updates Label")
        self.resize(340, 160)

        self.label = QLabel("Status: unchecked")
        self.label.setStyleSheet("font-size: 16px;")

        self.checkbox = QCheckBox("Subscribe to newsletter")
        self.checkbox.stateChanged.connect(self.update_label)

        layout = QVBoxLayout()
        layout.addWidget(self.checkbox)
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update_label(self):
        if self.checkbox.isChecked():
            self.label.setText("Status: checked (subscribed)")
        else:
            self.label.setText("Status: unchecked")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
