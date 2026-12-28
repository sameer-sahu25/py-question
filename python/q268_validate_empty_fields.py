"""
Question 268 (Medium)
Validate empty fields and show an error message.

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
    QMessageBox,
)


class ValidatedLoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Validated Login")
        self.resize(340, 200)

        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)

        form = QFormLayout()
        form.addRow("Username:", self.username)
        form.addRow("Password:", self.password)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red;")

        submit = QPushButton("Submit")
        submit.clicked.connect(self.submit)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(self.error_label)
        layout.addWidget(submit)
        self.setLayout(layout)

    def submit(self):
        username = self.username.text().strip()
        password = self.password.text().strip()

        if not username or not password:
            message = "Both username and password are required."
            self.error_label.setText(message)
            # A popup gives a clear, visible error to the user.
            QMessageBox.warning(self, "Validation Error", message)
            return

        self.error_label.setText("")
        QMessageBox.information(self, "Success", "Login details accepted.")


def main():
    app = QApplication(sys.argv)
    window = ValidatedLoginForm()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
