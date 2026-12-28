"""
Question 265 (Medium)
Group radio buttons and set a default selection.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QRadioButton,
    QButtonGroup,
    QLabel,
    QVBoxLayout,
)


class RadioGroupExample(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Grouped Radio Buttons")
        self.resize(340, 220)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Choose a size:"))

        # QButtonGroup keeps radios mutually exclusive and lets us track
        # which one is selected by ID.
        self.group = QButtonGroup(self)

        options = {"Small": 0, "Medium": 1, "Large": 2}
        self.default = None
        for text, id_ in options.items():
            radio = QRadioButton(text)
            self.group.addButton(radio, id_)
            layout.addWidget(radio)
            if text == "Medium":
                radio.setChecked(True)  # default selection
                self.default = radio

        self.group.buttonClicked.connect(self.on_select)

        self.label = QLabel("Default selection: Medium")
        layout.addWidget(self.label)

        self.setLayout(layout)

    def on_select(self, button):
        self.label.setText(f"Selected: {button.text()} (id {self.group.id(button)})")


def main():
    app = QApplication(sys.argv)
    window = RadioGroupExample()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
