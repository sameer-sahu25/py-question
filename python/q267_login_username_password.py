"""
Question 267 (Medium)
Build a login form with username and password fields.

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
    QFormLayout,
    QVBoxLayout,
)


class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(320, 180)

        self.username = QLineEdit()
        self.username.setPlaceholderText("username")

        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)  # mask the text
        self.password.setPlaceholderText("password")

        form = QFormLayout()
        form.addRow("Username:", self.username)
        form.addRow("Password:", self.password)

        login_btn = QPushButton("Sign In")
        login_btn.clicked.connect(self.login)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(login_btn)
        self.setLayout(layout)

    def login(self):
        print(f"Username entered: {self.username.text()}")
        print("Password length:", len(self.password.text()))


def main():
    app = QApplication(sys.argv)
    window = LoginForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
