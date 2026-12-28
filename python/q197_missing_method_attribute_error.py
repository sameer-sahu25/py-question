"""
Question 197 (Medium): Explain what happens when an object does not provide the
method expected by a function.

Solution for Python Logic-Building Question Bank
"""


class Email:
    def send(self, message):
        print(f"Email sent: {message}")


class BrokenChannel:
    # Deliberately has NO send() method.
    def something_else(self):
        pass


def notify(channel, message):
    channel.send(message)


def explain():
    print("If an object lacks the method a function expects, Python raises an")
    print("AttributeError at the moment of the call (no compile-time check).")
    print()
    print("Python is duck-typed: correctness depends on the object actually")
    print("having the required attribute/method at runtime.")
    print()
    print("Ways to handle it:")
    print("  - hasattr(obj, 'send') check before calling")
    print("  - try/except AttributeError")
    print("  - define a common base class / Protocol / ABC as a contract")


if __name__ == "__main__":
    explain()

    # Working case.
    notify(Email(), "Hello")

    # Failing case: caught so the demo keeps running.
    try:
        notify(BrokenChannel(), "Hello")
    except AttributeError as err:
        print(f"\nCaught AttributeError: {err}")

    # Using hasattr() to avoid the error.
    if hasattr(BrokenChannel(), "send"):
        print("BrokenChannel has send()")
    else:
        print("BrokenChannel does NOT have send() -> skip it")
