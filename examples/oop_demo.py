from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def calculate_bonus(self):
        pass

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.20


class Manager(Employee):
    def calculate_bonus(self):
        return self.salary * 0.30


class Tester(Employee):
    def calculate_bonus(self):
        return self.salary * 0.15


if __name__ == "__main__":
    employees = [Developer("Irfan", 80000), Manager("Rahul", 100000), Tester("Amit", 60000)]
    for employee in employees:
        employee.display_details()
        print("Bonus:", employee.calculate_bonus())
        print("------------------")