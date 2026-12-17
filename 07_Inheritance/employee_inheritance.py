class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary
    def display(self):
        print("Name of employee is: ",self.name)
        print("ID of employee is: ",self.employee_id)
        print("Salary of employee is: ",self.salary)
    def give_raise(self,amount):
        self.salary+=amount

class Manager(Employee):
    def __init__(self,name,employee_id,salary,department):
        super().__init__(name,employee_id,salary)
        self.department=department
    def display(self):
        print("Name of employee is: ",self.name)
        print("ID of employee is: ",self.employee_id)
        print("Salary of employee is: ",self.salary)
        print("Department of employee is: ",self.department)

class Developer(Employee):
    def __init__(self,name,employee_id,salary,programming_language):
        super().__init__(name,employee_id,salary)
        self.programming_language=programming_language
    def display(self):
        print("Name of employee is: ",self.name)
        print("ID of employee is: ",self.employee_id)
        print("Salary of employee is: ",self.salary)
        print("Programming Language of employee is: ",self.programming_language)

e1=Manager("Ali","M101",100000,"HR")
e2=Developer("Sara","D101",120000,"Python")
e1.display()
e2.display()
e1.give_raise(10000)
e2.give_raise(15000)
e1.display()
e2.display()
e3=Employee("Ahmed","E101",80000)
e3.give_raise(5000)
e3.display()
