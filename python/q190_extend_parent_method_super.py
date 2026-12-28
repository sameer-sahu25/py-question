"""
Question 190 (Medium): Extend a parent method in a child class while also
calling the parent implementation.

Solution for Python Logic-Building Question Bank
"""


class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f"{self.name} is working.")


class Manager(Employee):
    def work(self):
        super().work()  # reuse the parent implementation
        print(f"{self.name} is also managing the team.")  # extend it


if __name__ == "__main__":
    # A plain employee uses the parent method as-is.
    Employee("Sam").work()
    print("-" * 30)
    # A manager runs the parent method AND adds its own behaviour.
    Manager("Asha").work()
