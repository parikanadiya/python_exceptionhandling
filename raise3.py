# Write a Python program to access list elements using index.
# Handle:
# Invalid index → IndexError
# Non-integer index → TypeError (use raise)

list=[1,"pari",67,90,"anjali"]
i=int(input("enter index number "))
try:
    if i>len(list):
        raise IndexError("invalid index")
    
    if(i<0):
        raise TypeError("Non-integer index ")
    print("value at given index")
    print(list[i]) 

except IndexError as ie:
    print("index error : ",ie)
except TypeError as te:
    print("type error : ",te)        