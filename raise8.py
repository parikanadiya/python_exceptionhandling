# Write a Python program to update the value of a given key in a dictionary.
# Raise:
# KeyError if key does not exist
# ValueError for invalid input

d={
    "pari":22,
    "anjali":90,
    "isha":89,
    "jiya":67
}

try:
 key=input("enter key you want to update value : ")
 if key not in d.keys():
    raise KeyError("key not found")
 value=input("enter updated value : ")
 val=int(value)
 if val<0:
    raise ValueError("invalid input")
 d[key]=val

 print("updated dictionary ",d)

except KeyError as ke:
  print("key error : ",ke)

except ValueError as ve:
  print("value error : ",ve)  
