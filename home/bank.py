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
    
