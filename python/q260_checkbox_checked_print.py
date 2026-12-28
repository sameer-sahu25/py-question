"""
Question 260 (Easy)
Create a checkbox and print whether it is checked.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QCheckBox, QVBoxLayout


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Checkbox Example")
        self.resize(320, 140)

        self.checkbox = QCheckBox("I agree to the terms")
        # stateChanged passes an int state; connect to a handler.
        self.checkbox.stateChanged.connect(self.on_state_changed)

        layout = QVBoxLayout()
        layout.addWidget(self.checkbox)
        self.setLayout(layout)

    def on_state_changed(self, state):
        # isChecked() returns a simple bool.
        print("Checked:", self.checkbox.isChecked())


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
