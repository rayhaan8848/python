# a = 20
# while a>=10:
#     print(a)
#     a-=2
# n=input("Enter the Number")
# n = int(n)
# a = 1
# while a<=10:
#     print(n,"x",a, "=",n*a)
#     a+=1

#task-3
# a=['sujan', 'ram', 'sujan', 'manoj']
# for i in a:
#     if i.startswith("s"):
#         continue
#     print(i)


#Task one
# Write a program to print numbers from 1 to 10 using a while loop.
# a = 1
# while a<=10:
#     print(a)
#     a+=1

#Task two ~ Continuously prompt the user for input. Exit the loop only when the user types 'stop'.

# a = input("keep entering the word: ")
# while  a != 'stop':
#     print(f'you entered {a},please enter stop: ')
#     a = input("keep entering the word: ")
# else:
  
#     print(f'you entered {a},loop ended!!!!')

#task three ~ Simulate a PIN verification system. The user gets exactly 3 attempts. Show an error message after each wrong attempt and lock the account when all attempts are exhausted.

# pin = 1234
# attempt = 3
# user = int(input('enter pin: '))

# while user != pin and attempt > 1:
#     attempt -= 1
#     print(f'invalid pin,Try again!!!!')
#     print(f'attempt left is {attempt}')
#     user = int(input('enter pin: '))

# if user == pin:
#     print(f'acess granted!!')
# else:
#     print('attempt finished ,Id locked!!!!')

#task four ~ Sum of Digits of a Number

# user = int(input("enter the number"))
# total = 0
# while user > 0:
#     last_digit = user %10
#     total += last_digit
#     user = user // 10
# print(total)


#task five
# a = 2
# while a<=20:
#   print(a)
#   a+=2

# task-> 6

# num = int(input("Enter the number:" ))
# rev = 0
# while num > 0:
#     last_digit = num % 10
#     rev = rev*10 + last_digit
#     num = num//10
    
# print(rev)

#task -> 7
# num = int(input("Enter the number"))
# count = 0
# while num >0:
#     num = num // 10
#     count+=1
# print(count)

#task-->
# a = [8, 3, 5, 12, 5, 8, 9, 19]

# a = a[0]
# b = a[0]


# for num in a:
#     if num < a:
#         a = num
    
#     if num > b:
#         b = num

# print("Smallest value:", a)
# print("Largest value:", b)


# task9
# user_input ="my name is sujan"
# index =0
# while index<len(user_input):
#     print(user_input[index])
#     index+=1
# print()


#task10

# num =1 

# while num<=5:
#     print(f"mul of table:{num}")
    
#     i = 1
#     while i<=10:
#         print(f"{num} X {i} = {num*i}")
#         i +=1 
#     print()











    

    



