"""
Question 259 (Medium)
Create a simple calculator interface with buttons and a display.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QGridLayout,
)


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator")
        self.resize(280, 300)

        # Display that also allows manual typing.
        self.display = QLineEdit()
        self.display.setAlignment(self.display.alignment())
        self.display.setReadOnly(True)
        self.display.setStyleSheet("font-size: 20px; padding: 6px;")

        grid = QGridLayout()
        grid.addWidget(self.display, 0, 0, 1, 4)  # span all 4 columns

        # Button layout, row by row.
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
        ]
        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(lambda _, t=text: self.on_button(t))
            grid.addWidget(btn, row, col)

        # Clear button spanning the bottom row.
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.on_clear)
        grid.addWidget(clear_btn, 5, 0, 1, 4)

        self.setLayout(grid)
        self.expression = ""

    def on_button(self, text):
        if text == "=":
            self.evaluate()
        else:
            self.expression += text
            self.display.setText(self.expression)

    def evaluate(self):
        try:
            # NOTE: eval is fine for a learning demo; never use it on
            # untrusted input in production code.
            result = eval(self.expression)
            self.display.setText(str(result))
            self.expression = str(result)
        except Exception:
            self.display.setText("Error")
            self.expression = ""

    def on_clear(self):
        self.expression = ""
        self.display.clear()


def main():
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
