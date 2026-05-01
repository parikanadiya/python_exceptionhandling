# Write a Python program to store employee details using a list of dictionaries.
# Perform:
# Add employee
# Search employee by ID
# Delete employee
# Use exception handling with raise to handle:
# Employee not found → ValueError
# Invalid index → IndexError
# Missing key → KeyError


employees = []

def add():
    emp = {}

    emp["id"] = input("Enter ID: ")
    emp["name"] = input("Enter Name: ")
    emp["salary"] = input("Enter Salary: ")

    if emp["id"] == "" or emp["name"] == "":
        raise KeyError("Missing ID or Name")

    if not emp["salary"].isdigit():
        raise ValueError("Salary must be numeric")

    employees.append(emp)
    print("Employee added successfully")


def search():
    empid = input("Enter ID to search: ")

    for emp in employees:
        if emp["id"] == empid:
            print("Employee found:", emp)
            return

    raise ValueError("Employee not found")


def delete():
    empid = input("Enter ID to delete: ")

    for i in range(len(employees)):
        if employees[i]["id"] == empid:
            employees.pop(i)
            print("Employee deleted successfully")
            return

    raise IndexError("Employee not found")


while True:
    print("\n1.Add  2.Search  3.Delete  4.Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add()

        elif choice == 2:
            search()

        elif choice == 3:
            delete()

        elif choice == 4:
            break

        else:
            raise ValueError("Invalid choice")

    except ValueError as ve:
        print("ValueError:", ve)

    except KeyError as ke:
        print("KeyError:", ke)

    except IndexError as ie:
        print("IndexError:", ie)