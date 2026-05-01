# Write a Python program to search for an element in a list.
# If the element is not found, raise a ValueError
# Use exception handling to display appropriate message


list=["pari",22,"@",56,"jiya"]
value=input("enter value you want to search : ")

try:
    if value in list:
        print("element found at index : ",list.index(value))
    if value not in list:
        raise ValueError("element not found")
except ValueError as ve:
    print("ValueError : ",ve)    