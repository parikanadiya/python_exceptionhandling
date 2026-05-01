
# Write a Python program to accept elements in a list and find the sum.
# Raise a ValueError if:
# List is empty
# Input is non-numeric


lst = []

n = int(input("Enter number of elements: "))

if n == 0:
    raise ValueError("List is empty")

for i in range(n):
    value = input("Enter element: ")

    if not value.isdigit():
        raise ValueError("Input is non-numeric")

    lst.append(int(value))

total = 0

for i in range(n):
    total = total + lst[i]

print("List:", lst)
print("Sum:", total)
