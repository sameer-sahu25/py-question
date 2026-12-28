"""
Question 270 (Medium)
Style a login form with consistent spacing, borders and rounded buttons.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
"""

import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QFormLayout,
)


class StyledLoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Styled Login")
        self.resize(360, 240)

        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)

        form = QFormLayout()
        form.setSpacing(12)  # consistent vertical spacing
        form.addRow("Username:", self.username)
        form.addRow("Password:", self.password)

        login_btn = QPushButton("Login")
        login_btn.setObjectName("loginButton")

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)
        layout.addWidget(QLabel("Sign in to continue"))
        layout.addLayout(form)
        layout.addWidget(login_btn)
        self.setLayout(layout)

        # One stylesheet applied to the whole form keeps styling consistent.
        self.setStyleSheet(
            "QLineEdit {"
            "  padding: 8px;"
            "  border: 1px solid #bbb;"
            "  border-radius: 6px;"
            "}"
            "QPushButton#loginButton {"
            "  background-color: #2196F3;"
            "  color: white;"
            "  padding: 10px;"
            "  border: none;"
            "  border-radius: 8px;"   # rounded button
            "  font-size: 15px;"
            "}"
            "QPushButton#loginButton:hover {"
            "  background-color: #1976D2;"
            "}"
        )


def main():
    app = QApplication(sys.argv)
    window = StyledLoginForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
