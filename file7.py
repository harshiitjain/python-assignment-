class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_person(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Employee:
    def __init__(self, emp_id, salary):
        self.emp_id = emp_id
        self.salary = salary

    def show_employee(self):
        print(f"ID: {self.emp_id}")
        print(f"Salary: {self.salary}")

class Manager(Person, Employee):
    def __init__(self, name, age, emp_id, salary, department):
        Person.__init__(self, name, age)
        Employee.__init__(self, emp_id, salary)
        self.department = department

    def show_manager(self):
        self.show_person()
        self.show_employee()
        print(f"Department: {self.department}")

mgr = Manager("Amit", 35, "M101", 85000, "IT")
mgr.show_manager()