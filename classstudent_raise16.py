class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        

    def show(self,marks):

        
        if not str(marks).isdigit():
            raise ValueError(" non-numeric marks are entered")  
        
        self.marks=int(marks)
        
        if marks<0 or marks>100:
            raise ValueError("marks is invalid") 

       

        print("name : ",self.name)
        print("marks : ",self.marks) 

s1=Student("pari",89)
try:
    s1.show(20)
    s1.show(-1)  
    s1.show("pari")
except ValueError as ve:
    print("value error : ",ve)          