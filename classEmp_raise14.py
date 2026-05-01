
# Write a Python program to create a class Employee with:
# Attributes: emp_id, name, salary
# Method to update salary
#       Use exception handling with raise to:
# Raise ValueError if salary is negative
# Raise ValueError if invalid input is given

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def update_salary(self, salary):

        # check invalid input (non-numeric)
        if not str(salary).isdigit():
            raise ValueError("Invalid input: salary must be numeric")

        salary = int(salary)

        # check negative salary
        if salary < 0:
            raise ValueError("Salary cannot be negative")

        self.salary = salary
        print("Updated Employee Details:")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


# creating object
e1 = Employee(101, "Anjali", 30000)

try:
    e1.update_salary(50000)
    e1.update_salary(-100)
    e1.update_salary("abc")

except ValueError as ve:
    print("ValueError:", ve)