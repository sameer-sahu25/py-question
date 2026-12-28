"""
Question 255 (Medium)
Build a login form using QGridLayout or nested layouts.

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
    QGridLayout,
)


class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Form")
        self.resize(320, 160)

        grid = QGridLayout()
        # Row/column addressing: grid.addWidget(widget, row, column)
        grid.addWidget(QLabel("Username:"), 0, 0)
        grid.addWidget(QLineEdit(), 0, 1)

        grid.addWidget(QLabel("Password:"), 1, 0)
        password = QLineEdit()
        password.setEchoMode(QLineEdit.Password)  # hide typed characters
        grid.addWidget(password, 1, 1)

        login_button = QPushButton("Login")
        grid.addWidget(login_button, 2, 0, 1, 2)  # span two columns

        self.setLayout(grid)


def main():
    app = QApplication(sys.argv)
    window = LoginForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
