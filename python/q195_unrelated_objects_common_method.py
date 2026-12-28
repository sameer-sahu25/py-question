"""
Question 195 (Easy): Pass two unrelated objects to a function if both implement
the required method.

Solution for Python Logic-Building Question Bank
"""


class Robot:
    # Unrelated to Printer, but has the same method name.
    def report(self):
        print("Robot reporting status.")


class Printer:
    def report(self):
        print("Printer reporting status.")


def request_report(obj):
    """Only requires that obj has a report() method."""
    obj.report()


if __name__ == "__main__":
    request_report(Robot())
    request_report(Printer())
