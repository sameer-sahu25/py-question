"""
Question 199 (Medium): Create a utility class with methods for validating
email-like text and formatting a phone number.

Solution for Python Logic-Building Question Bank
"""

import re


class Validator:
    EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    @staticmethod
    def is_valid_email(text):
        """Very small email-like validation: something@something.something."""
        return bool(Validator.EMAIL_RE.match(text))

    @staticmethod
    def format_phone(number):
        """Format 10 digits as (XXX) XXX-XXXX; raises on bad input."""
        digits = re.sub(r"\D", "", number)
        if len(digits) != 10:
            raise ValueError("Phone number must contain 10 digits.")
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"


if __name__ == "__main__":
    print("Email valid?  ", Validator.is_valid_email("asha@example.com"))
    print("Email valid?  ", Validator.is_valid_email("bad-email"))
    print("Phone format: ", Validator.format_phone("1234567890"))
    print("Phone format: ", Validator.format_phone("123-456-7890"))
