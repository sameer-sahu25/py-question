"""
Question 266 (Easy)
Read a name from QLineEdit when a button is clicked.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QLabel,
    QVBoxLayout,
)


class NameReader(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Read Name")
        self.resize(340, 180)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your name")

        read_btn = QPushButton("Read Name")
        read_btn.clicked.connect(self.read_name)

        self.output = QLabel("")

        layout = QVBoxLayout()
        layout.addWidget(self.name_input)
        layout.addWidget(read_btn)
        layout.addWidget(self.output)
        self.setLayout(layout)

    def read_name(self):
        # text() returns the current contents of the line edit.
        name = self.name_input.text()
        self.output.setText(f"Hello, {name}!" if name else "Please enter a name.")


def main():
    app = QApplication(sys.argv)
    window = NameReader()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
