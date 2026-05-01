# Write a Python program to search a value using a key in a dictionary.
# If key is not found, raise KeyError
# Handle exception and display message
dict={
    "pari":22,
    "anjali":90,
    "isha":89,
    "jiya":67
}

key=input("enter key you want to found value : ")
if key not in dict.keys():
    raise KeyError("key not found")
else:
    print("value found : ",dict[key])
    