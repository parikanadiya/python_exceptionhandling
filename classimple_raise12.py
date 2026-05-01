# Write a Python program to create a class BankAccount with methods:
# deposit(amount)
# withdraw(amount)
# display_balance()
#          Use exception handling with raise to:
# Raise ValueError if amount is negative
# Raise ValueError if withdrawal amount exceeds balance

class Bank:
    def __init__(self):
        self.balance=5000

    def deposite(self,amount):
        if amount<0:
            raise ValueError("amount is nagative")
        self.balance=self.balance+amount
        print("balance : ",self.balance)

    def withdraw(self,amount):
         if amount<0:
            raise ValueError("amount is nagative")
         if amount>self.balance:
             raise ValueError(" withdrawal amount exceeds balance")
         self.balance=self.balance-amount
         print("balance : ",self.balance)

b1=Bank();
try:
    b1.deposite(3000)
    b1.deposite(3000)
    b1.withdraw(3000)
    b1.withdraw(9000)
except ValueError as ve:
    print("value error : ",ValueError)             

        



