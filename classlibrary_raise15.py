class Libray:
    def __init__(self):
        self.lib={
            1:"python book",
            2:"java book",
            3:"ABC book"
        }

    def add(self,id,name):
        self.lib[id]=name

        print(self.lib)  

    def ibook(self,id):
        if id not in self.lib:
            raise KeyError("book not found")

        if self.lib[id]=="issued":
            raise ValueError("book is not available")
        
        self.lib[id]="issued"
        print("book issued")

    def rbook(self,id,name):
         if id not in self.lib:
            raise KeyError("book not found")
         
         self.lib[id]=name
         print("book returned")

l1=Libray()

try:
    l1.add(5,"XYZ")
    l1.add(6,"pari")
    l1.ibook(11)
    l1.rbook(6,"pari")

except KeyError as ke:
    print("key error : ",ke)

except ValueError as ve:
    print("value error : ",ve)    


             