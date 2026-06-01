'''
Task 1
Bank Account System
Design and implement a secure BankAccount class that models a real-world bank account using Python's data-hiding and encapsulation principles. Your implementation must prevent direct external access to sensitive financial data.
Private Attributes (must use name mangling):
• __balance — stores the current account balance (float) • __pin — stores the 4-digit security PIN (integer)
Required Methods:
• __init__(pin, initial_balance=0) — constructor to initialise account • deposit(amount) — add a valid positive amount to balance
• withdraw(amount, pin) — deduct amount after PIN verification
• check_balance(pin) — return balance only if PIN matches
• change_pin(old_pin, new_pin) — allow secure PIN change
'''

# class BankAccount:
#     def __init__(self, pin, initial_balance=0):
#         self.__balance = float(initial_balance)
#         self.__pin = pin

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited: {amount}. New balance: {self.__balance}")
#         else:
#             print("Deposit amount must be positive.")

#     def withdraw(self, amount, pin):
#         if pin != self.__pin:
#             print("Incorrect PIN. Withdrawal denied.")
#             return

#         if amount <= 0:
#             print("Withdrawal amount must be positive.")
#         elif amount > self.__balance:
#             print("Insufficient balance.")
#         else:
#             self.__balance -= amount
#             print(f"Withdrawn: {amount}. Remaining balance: {self.__balance}")

#     def check_balance(self, pin):
#         if pin == self.__pin:
#             return self.__balance
#         else:
#             return "Incorrect PIN. Access denied."

#     def change_pin(self, old_pin, new_pin):
#         if old_pin == self.__pin:
#             if len(str(new_pin)) == 4:
#                 self.__pin = new_pin
#                 print("PIN changed successfully.")
#             else:
#                 print("New PIN must be 4 digits.")
#         else:
#             print("Incorrect old PIN. Cannot change PIN.")


# account = BankAccount(1234, 10000)

# account.deposit(500)
# account.withdraw(200, 1234)

# print(account.check_balance(1234))

# account.change_pin(1234, 5678)

'''

question Number:- 2
'''

# class Student():
#     def __init__(self, name, roll_num):
#         self.__name=name
#         self.__roll_num=roll_num
#         self.__marks={}
#         self.__attendance=0.0
#     def set_marks(self, subject, score):
#         assert 0<=score <=100, 'Marks must between 0, 100'
#         self.__marks[subject]=score 

#     def get_marks(self, subject):
#         return self.__marks.get(subject,"Subject Not Found")

#     def set_attendance(self, percentage):
#         assert 0<=percentage <=100, 'percentage must be between 0-100'
#         self.__attendance=percentage
#         print("Attendance add successfully")


#     def get_attendance(self):
#         return self.__attendance
        
#     def get_gpa(self):
#         if not self.__marks:
#             return 0
#         total = 0
#         for score in self.__marks.values():
#             if score >= 90:
#                 total += 4.0

#             elif score >= 80:
#                 total += 3.5

#             elif score >= 70:
#                 total += 3.0

#             elif score >= 60:
#                 total += 2.5

#             elif score >= 50:
#                 total += 2.0

#             elif score >= 40:
#                 total += 1.0

#             else:
#                 total += 0.0
#         return round(total/len(self.__marks),2)
    
#     def get_result(self):
#         print("\n========= RESULT CARD =========")

#         print(f"Name       : {self.__name}")
#         print(f"Roll No    : {self.__roll_num}")
#         print(f"Attendance : {self.__attendance}%")
        
#         if self.__attendance<75:
#             print("Not eligible")
#             return
#         failed = False
#         print("\n Subjects: ")

#         for subject, score in self.__marks.items():
#             status = "pass" if score >= 40 else "Fail"

#             if score< 40:
#                 failed = True

#             print(f"{subject}: {score}-->{status}")

#         print(f"Final Result : {"Fail" if failed else "PASS"}")
#         print("GPA: ", self.get_gpa())

# s1=Student("Rohan", 21)

# s1.set_marks("math", 90)
# s1.set_marks("Science", 80)
# s1.set_marks("Science", 80)
# s1.set_attendance(90)

# print(s1.get_marks("math"))
# print("Attendance:", s1.get_attendance())
# s1.get_result()


#Question Number 3




        

        
    
            


    







    