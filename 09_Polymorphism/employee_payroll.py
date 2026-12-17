class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, amount):
        if amount < 0:
            raise ValueError("Invalid salary!")
        self.__salary = amount

    def display(self):
        print("Name:", self.name)
        print("ID:", self.employee_id)
        print("Salary:", self.salary)

    def calculate_pay(self):
        return self.salary

    def give_raise(self, amount):
        if amount < 0:
            raise ValueError("Invalid raise amount!")
        self.salary = self.salary + amount

class Manager(Employee):
    def __init__(self, name, employee_id, salary, bonus):
        super().__init__(name, employee_id, salary)
        self.bonus = bonus

    def calculate_pay(self):
        return self.salary + self.bonus

class Developer(Employee):
    def __init__(self, name, employee_id, salary, project_bonus):
        super().__init__(name, employee_id, salary)
        self.project_bonus = project_bonus

    def calculate_pay(self):
        return self.salary + self.project_bonus

class Intern(Employee):
    def __init__(self, name, employee_id, salary, stipend):
        super().__init__(name, employee_id, salary)
        self.stipend = stipend

    def calculate_pay(self):
        return self.stipend

def show_payroll(employees):
    for employee in employees:
        employee.display()
        print("Total Pay:", employee.calculate_pay())
        print("--------------------")

employees = [
    Manager("Alice Johnson", "M001", 80000, 15000),
    Developer("Bob Smith", "D001", 70000, 5000),
    Developer("Carla Diaz", "D002", 72000, 6000),
    Intern("Dan Lee", "I001", 20000, 2000)
]

show_payroll(employees)

