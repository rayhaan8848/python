"""
Function Task
Write a Python function to find the maximum of three numbers.
Write a Python function to sum all the numbers in a list.
Write a function that take list of string and show only string  which are start with s
Write a Python function to multiply all the numbers in a list
Write a Python function to calculate the factorial of a number
Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
Write a Python program to print the even numbers from a given list.
"""

# 1. Write a Python function to find the maximum of three numbers.
# def maximum (a, b, c):
#     if a>b and c>a:
#         print("a is greater")
#     elif a<b and b>c:
#         print("b is greater ") 
#     else:
#         print("c is greater")
# maximum(10, 20, 30)
# maximum(10, 40, 30)
# maximum(50, 20, 30)

#Write a Python function to sum all the numbers in a list.

# def two():
#     a = [1,3,5,6,7,8,9]
#     c=sum(a)
#     print(c)
# two()

# num = [1,2,3,4]

#Write a function that take list of string and show only string  which are start with s

# def group(name):
#     a = []
#     for i in name:
#         if i.startswith("s"):
#             a.append(i)
#     return(a)
# x = group(["rohan", "suyog, serjan, sujan"])
# print(x)

#Write a Python function to multiply all the numbers in a list

# def number(a):
#     total = 1
#     for i in a:
#         total*=i # total = total * i
#     return total
# b = number([1,2,4,5,6])
# d = number([1,2,4,5,6])
# print(b)
# print(d)

# Write a Python function to calculate the factorial of a number

# def fac(a):
#     total = 1
#     for i in range(1, a+1):
#         total *= i
#     return total
# num_2 =fac(5)
# print(num_2)

#Write a Python program to print the even numbers from a given list.


# def check_even(num):
#     for i in num:  # 1 2
#         if i%2==0:
#             print(i)
# check_even([1,2,3,4,5,6,10])

#Write a Python function that takes a number as a 
# parameter and checks whether the number is prime or not.

# num = int(input("Enter you Number: "))
# if num>1:
#     for i in range(2, num):# 2,3
#         if  num % i == 0:
#            print("this is not prime number")
#            break
           
#     else:
#         print("this is prime number")
# else:
#    print("this is not prime")
           
           
# def check_prime(num):
#     if num<=1:
#         return("this is prime")
#     else:
#         for i in range(2, num):
#             if num%i==0:
#                 return("this is not prime")
#             else:
#                 return("This is prime number ")
# y = check_prime(5)
# print(y)

            

 
           