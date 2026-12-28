"""
Question 179 (Medium): Create an Employee class with a method to calculate
annual salary.

Solution for Python Logic-Building Question Bank
"""


class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def annual_salary(self):
        return self.monthly_salary * 12


if __name__ == "__main__":
    emp = Employee("Asha", 5000)
    print(f"{emp.name} earns {emp.monthly_salary}/month")
    print("Annual salary:", emp.annual_salary())
