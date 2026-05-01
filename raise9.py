d={
    "pari":22,
    "anjali":90,
    "isha":89,
    "jiya":67
}
print("before delete : ",d)
try:
    key=input("enter key you want to delete value : ")
    if key not in d.keys():
        raise KeyError("key not found")
    del d[key]

except KeyError as ke:
    print("keyError : ",ke)    

print("after delete : ",d)    