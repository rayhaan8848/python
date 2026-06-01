# Define a global variable name = "Alice".
# Write a function change_name() that:
# Declares a local variable name = "Bob" (without global).
# Then uses global name to change the global name to "Charlie".
# Print name before and after calling the function

# name = "Alice"
# def change_name():
#     local_name = "Bob"
#     print(f"local variable name is {local_name}")
#     global name
#     name = "charlie"
#     return name
# print(f"Before calling the function is {name}")
# print(f"After calling the function is {change_name()}")

# Create a lambda function calculate that takes three
# arguments (a, b, c) and returns (a + b) * c.

# cal = lambda a, b, c : (a+b)*c
# print(cal(10, 12, 15))


# Create a lambda function reverse_string that takes a string 
# and returns it reversed (e.g., "hello" → "olleh")

# a = "hello"
# b = a[::-1]
# print(b)

# a = lambda : "hello" [::-1]
# print(a())

# Create a lambda function square that takes a number and returns its square.
# a = lambda b : b**2
# print(a(5))

'''
Task 2: Default Arguments
Create a function greet_user() that takes name with a 
default value of "Guest" and greeting with a default value of "Hello". 
The function should print the greeting message. Call this function:
Without any arguments
With only the name argument
With both arguments
'''
# def greet_user(name = "Guest", greeting = "hell0"):
#     print(f"your name is {name}")
#     print(f"greeting, my name is {name}")
# greet_user()
# greet_user(name="rohan")
# greet_user(name='sujan', greeting="namasete")


"""

print("Welcome to Banking System")
Balance = 100000


def info():
    global Balance
    while True: 
        print('''=======choices=======
          1. Deposit Money
          2.Withdraw money
          3. Check balance
          4.Exit
          ''')
        choices = input("Enter the Number for your purpose")
        if choices == "1":
            deposite_amt = float(input("Enter the amount you want to deposit: Rs "))
            deposite_amt+=Balance
            print(f"deposite successful. Your new amount is {deposite_amt}")
        elif choices == "2":
            withdraw_amt = int(input("Enter the amount you want"))
            if withdraw_amt<Balance:
                Balance-=withdraw_amt
                print(f"{withdraw_amt} debited succesfully.")
            else:
                print("Insufficient Balance! ")
        elif choices == "3":
               print(f"Your Current balance is {Balance}")
        elif choices == "4":
             print("Thankyou for using us")
        break
info()
    
"""
