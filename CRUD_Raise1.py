# Write a Python program to perform Create, Read, Update, and Delete (CRUD) operations on a list.
# Accept elements from the user
# Perform operations based on user choice
# Use exception handling and raise to handle:
# Invalid index → IndexError
# Invalid input → ValueError

def create(student):
    value=input("enter value : ")
    if len(value)==0:
        raise ValueError("empty input not allowed")
    student.append(value)

def read(student):
    print("List : ",student)

def update(student):
    i=int(input("enter index number you want to update : "))
    if i<0 or i>len(student):
        raise IndexError("invalid index")
    value=input("enter new value")
    if len(value)==0:
        raise ValueError("empty input not allowed") 
    student[i]=value

def delete(student):
    i=int(input("enter index number you want to delete : "))
    if i<0 or i>len(student):
        raise IndexError("invalid index")
    student.pop(i)


student=[]

while True:
    print("\n1.create")
    print("2.read")
    print("3.update")
    print("4.delete")
    print("5.exit")

    try:
        choice=int(input("enter your choice : "))

        if choice==1:
            create(student)

        elif choice==2:
            read(student)    

        elif choice==3:
            update(student)       

        elif choice==4:
            delete(student)

        elif choice==5:
            break
        else:
            raise ValueError("Invalid choice")

    except ValueError as ve:
        print("valueError : ",ve)  

    except IndexError as ie:
        print("index Error : ",ie)               