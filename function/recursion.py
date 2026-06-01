"""
recursion:- a function calling itselt again and adain to complete a value

def show(n):
    if == 5:
        return
    print("sipalaya info tech", n)
    show(n+1)
show(0)


def fact(n):
    if n==1 or n==0:
        return 1
    return n*fact(n-1)

print(fact(0))
"""
# def fact(n):
#     if n==1 or n==0:
#         return 1
#     return n*fact(n-1)

# print(fact(5))


# import sys
# sys.setrecursionlimit(5000)
# print(sys.getrecursionlimit())

# def show(n):
#     if n == 5:
#         return
#     print("sipalaya info tech", n)
#     show(n+1)
# show(0)

def summ(n):
    if n==0:
        return 0
    return n%10 +summ(n//10)
print(summ(555)) 