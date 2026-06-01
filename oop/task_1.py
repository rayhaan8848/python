''''
Write a Python program to create a calculator class. 
Include methods for basic arithmetic operations
'''

# class Calc:
#     def __init__(self, symbol, num_1, num_2):
#         self.symbol=symbol
#         self.num_1=num_1
#         self.num_2=num_2

#     def operation(self):
#         if self.symbol=="+":
#             print(self.num_1+self.num_2)

#         elif self.symbol=="-":
#             print(self.num1-self.num_2)
#         elif self.symbol=="*":
#             print(self.num_1*self.num_2)
#         elif self.symbol=="/":
#             if self.num_2==0:
#                 print("i am sorry")
#             print(self.num_1/self.num_2)
    
# a=Calc("+", 1 , 3)
# a.operation()


'''
Write a Python program to create a person class. 
Include attributes like name, country and date of birth.
Implement a method to determine the person's age'''

# class Person:
#     def __init__(self, name, country, dob,c_year):
#         self.name=name
#         self.country=country
#         self.dob=dob
#         self.c_year=c_year
    
#     def date(self, ):
#         print(f"Your are {self.name}, Your Country is {self.country}, Your age is {self.c_year-self.dob}")

# a=Person("Rohan", "Nepal", 2004, 2026)
# a.date()
    

'''
Bank Account System
Create a class BankAccount with attributes like account_number, owner_name, and balance.
Include methods for:
Depositing money.
Withdrawing money (ensure sufficient balance).
Checking the account balance
'''

# class BankAccount:
#     def __init__(self, account_num, owner_name, balance=1000):
#         self.account_num=account_num
#         self.owner_name=owner_name
#         self.balance=balance
    
#     def deposite(self):
#         deposite_amt = float(input("Enter the amount you want to deposit: Rs "))
#         deposite_amt+=self.balance
#         print(f"deposite successful. {self.owner_name} g your new amount is {deposite_amt} on your {self.account_num}")
    
#     def withdraw(self):
#         withdraw_amt = int(input("Enter the amount you want"))
#         if withdraw_amt<self.balance:
#                 self.balance-=withdraw_amt
#                 print(f"{withdraw_amt} debited succesfully.")
#         else:
#             print("paisa xaina yar")
    
#     def balance(self):
#         print(f"Your balance is{self.balance}")

# money=BankAccount(9840, "Rohan")
# money.deposite()


'''
Rectangle Class

Create a class named Rectangle.

Requirements:
Attributes:
length
breadth
Method:
area() → return area of rectangle
Formula:

Area=length×breadth
'''

# class RectangeClass:
#     def __init__(self, length, breadth):
#         self.length=length
#         self.breadth=breadth

#     def area(self):
#         print(f"The are of reactange is {self.length*self.breadth}")

# Area=RectangeClass(12, 13)
# Area.area()
    
'''
Employee Class

Create a class named Employee.

Requirements:
Attributes:
name
salary
Method:
annual_salary() → calculate yearly salary
Formula:

Annual Salary=Monthly Salary×12
'''

# class Empoyee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     def paisa(self):
#         print(f"{self.name} g your anually salary is {self.salary*12}" )

# office=Empoyee("rohan", 120000)
# office.paisa()

'''


    


        


        
        