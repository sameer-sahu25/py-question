"""
Question 196 (Medium): Create different notification classes that implement
send() and use one common sender function.

Solution for Python Logic-Building Question Bank
"""


class EmailNotification:
    def send(self, text):
        print(f"[Email] {text}")


class PushNotification:
    def send(self, text):
        print(f"[Push] {text}")


class SlackNotification:
    def send(self, text):
        print(f"[Slack] {text}")


def send_all(notifiers, text):
    """One common sender that works with every notification type."""
    for notifier in notifiers:
        notifier.send(text)


if __name__ == "__main__":
    notifiers = [EmailNotification(), PushNotification(), SlackNotification()]
    send_all(notifiers, "Server is up.")
