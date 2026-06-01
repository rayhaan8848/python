print("🏧Welcome to atm🏧")
balance = 50000.00
pin = 8848

attempt = 4

while attempt>0:
    user= int(input("Enter your PIN"))
    if user == pin:
        while True:
            print('''
                =========MENU==========
                  1. Check your balance
                  2. Withdraw funds
                  3. Depostite funds
                  4. Exit
            ''')
            choice = input("Enter the choice [1-4]:")
            if choice=="1":
                print(f"your Current balance is {balance:.2f}")
                break
            elif choice =="2":
                withdraw_amt = float(input("Enter the amount you want to withdraw"))
                if balance > withdraw_amt:
                     balance-=withdraw_amt
                     print(f"{withdraw_amt} is debt from your account. remains is rs {balance:.2f}")
                     break
            elif choice == "3":
                deposit_amt = float(input("Enter the amount you want to deposit: Rs "))
                balance+=deposit_amt
                print(f"{deposit_amt} is credit in your account. Remaining balance:{balance:.2f}")
                break
            elif choice == "4":
                print("thanks your using us")
                break
            else:
                print('''
                     " please enter the number between 1-4"
                    ''')
        else:
            print("Invalid pin code, Please try agian later!!!")
            attempt-=1
            print(f"You have {attempt} Left")
        break
        print("too many attempt. try again later")
                
                        
