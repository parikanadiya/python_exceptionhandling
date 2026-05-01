# Write a Python program to perform Create, Read, Update, Delete operations on a dictionary.
# Accept key-value pairs from the user
# Use exception handling with raise to handle:
# Invalid key → KeyError
# Invalid input → ValueError
dict={}
def create(dict):
    key=input("enter key : ")
    value=input("enter value : ")

    if key in dict.keys():
        raise KeyError("key must be unique")
    if not value.isdigit():
        raise ValueError("value must be integer")
    
    dict[key]=value

def read(dict):
    print("Dictionary : ",dict)

def update(dict):
    key=input("enter key you want to update its value : ")
    value=input("enter updated value : ")
    if not value.isdigit():
        raise ValueError("value must be integer")
    
    dict[key]=value
    print("updated dictionary : ",dict) 

def delete(dict):
    dval=input("enter key you want to delete : " )
    if dval not in dict.keys():
        raise KeyError("key not found")
    del dict[dval]       

while True:
    

    print("\n1.create")
    print("2.read")
    print("3.update")
    print("4.delete")
    print("5.exit")

    try:
        choice=int(input("enter your choice : "))

        if choice==1:
            create(dict)

        elif choice==2:
            read(dict)    

        elif choice==3:
            update(dict)       

        elif choice==4:
            delete(dict)

        elif choice==5:
            break
        else:
            raise ValueError("Invalid choice")

    except ValueError as ve:
        print("valueError : ",ve)  

    except KeyError as ie:
        print("index Error : ",ie)                   
    

