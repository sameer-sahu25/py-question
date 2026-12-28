"""
Question 261 (Medium)
Create a preferences form with multiple independent checkboxes.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QCheckBox,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class PreferencesForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Preferences")
        self.resize(340, 240)

        # Each checkbox is independent (unlike radio buttons).
        self.options = {
            "Enable notifications": QCheckBox("Enable notifications"),
            "Dark mode": QCheckBox("Dark mode"),
            "Auto-save": QCheckBox("Auto-save"),
            "Show tips": QCheckBox("Show tips"),
        }

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Choose your preferences:"))
        for box in self.options.values():
            layout.addWidget(box)

        show_btn = QPushButton("Show Selections")
        show_btn.clicked.connect(self.show_selections)
        layout.addWidget(show_btn)

        self.setLayout(layout)

    def show_selections(self):
        selected = [name for name, box in self.options.items() if box.isChecked()]
        print("Selected:", selected if selected else "None")


def main():
    app = QApplication(sys.argv)
    window = PreferencesForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
