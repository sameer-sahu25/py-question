"""
Question 194 (Medium): Write one function that works with different objects
exposing the same method.

Solution for Python Logic-Building Question Bank
"""


class Email:
    def send(self, message):
        print(f"Email sent: {message}")


class SMS:
    def send(self, message):
        print(f"SMS sent: {message}")


def notify(channel, message):
    """Works with ANY object that has a send(message) method."""
    channel.send(message)


if __name__ == "__main__":
    notify(Email(), "Hello via email")
    notify(SMS(), "Hello via SMS")
