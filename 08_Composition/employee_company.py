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
class Department:
    def __init__(self,name):
        self.name=name
        self.employees=[]
    def add_employee(self, employee):
        self.employees.append(employee)
        print("Employee ",employee.name," added to ",self.name," .")
    def show_employees(self):
        for employee in self.employees:
            print(employee.name)

class Company:
    def __init__(self,name):
        self.name=name
        self.departments=[]
    def add_department(self, department):
        self.departments.append(department)
        print("Department ",department.name," added to ",self.name," .")
    def show_company(self):
            for department in self.departments:
                print(department.name)


e1=Manager("Ali","M101",100000,"HR")
e2=Developer("Sara","D101",120000,"Python")
e3=Employee("Ahmed","E101",80000)
d1=Department("Marketing")
d2=Department("Financial Security")
d1.add_employee(e1)
d1.add_employee(e3)
d2.add_employee(e2)
c1=Company("Alanga")
c1.add_department(d1)
c1.add_department(d2)
e1.display()
e2.display()
e3.display()
e1.give_raise(10000)
e2.give_raise(20000)
e3.give_raise(5000)
d1.show_employees()
d2.show_employees()
c1.show_company()


