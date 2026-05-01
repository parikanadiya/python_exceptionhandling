class Cal:
    def add(self,a,b):
        if a and b <0:
            raise ValueError("value must be integer")
        sum=a+  b
        print("sum : ",sum)

    def subtract(self,a,b):
        if a and b <0:
            raise ValueError("value must be integer")
        s=a-b
        print("subtraction : ",s)

    def multiply(self,a,b):
        m=a*b
        print("multiplication : ",m)

    def divide(self,a,b):
        if a and b <0:
           raise ValueError("value must be integer")
        if b==0:    
            raise ZeroDivisionError("division not allowed")
        d=a/b
        print("division : ",d) 

c1=Cal()
try:
    c1.add(2,8)
    c1.subtract(6,2)  
    c1.add(10,10)
    c1.divide(10,0)
except ValueError as ve:
    print("value error : ",ve)
except ZeroDivisionError as ze:
    print("zero division error : ",ze)              


