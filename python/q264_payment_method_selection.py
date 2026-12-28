"""
Question 264 (Medium)
Allow one selected payment method and display the choice.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QRadioButton,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class PaymentSelector(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Payment Method")
        self.resize(340, 240)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Choose one payment method:"))

        self.methods = [
            QRadioButton("Credit Card"),
            QRadioButton("Debit Card"),
            QRadioButton("PayPal"),
            QRadioButton("UPI"),
        ]
        for radio in self.methods:
            layout.addWidget(radio)

        confirm = QPushButton("Confirm")
        confirm.clicked.connect(self.show_choice)
        layout.addWidget(confirm)

        self.result = QLabel("Selected: (none)")
        layout.addWidget(self.result)

        self.setLayout(layout)

    def show_choice(self):
        # With no button group, radio buttons sharing the same parent are
        # mutually exclusive automatically: only one can be checked.
        for radio in self.methods:
            if radio.isChecked():
                self.result.setText(f"Selected: {radio.text()}")
                return
        self.result.setText("Selected: (none)")


def main():
    app = QApplication(sys.argv)
    window = PaymentSelector()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
