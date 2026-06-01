'''
#iterator: object that contain countable number value
(collection of countable number)

iterator are that number for which we can use iterator
#example

a = {
    "name":"rohan",
    "age":88 
    }

#high order function: map, filter, reduce

a= ["sujan", "xyz", "manojhari"]
print(max(a, key=len))
show(2, abc)

map: it applies special function in each item of iterable
syntax: map(function_name, iterator)

#example
n=[1,2,3,4,5]
def show(n):
    return n*n
ans = map(show,n)
print(list(ans))

'''

#syntax : lamda argument: expression
#v = lambda n: n*n

#op = map(v, n
#print(list(op))
# print(list(map(lambda n: n*n,n)))


#example task

# radius = [9, 18, 2, 5, 50]
# circle = []
# def show(radius):
#     return 3.1415*radius**2
# ans = map(show, radius)
# a = (list(ans))
# print(f"the are of all number are: {a}")


#solving using lambda

# print(list(map(lambda radius:3.1415*radius**2, radius)))

#question:- 2
# a =["sujan", "ram", "hari"]
# def new(a):
#     return a.upper()
# b =map(new,a)
# print(list(b))

# print(list(map(lambda a: a.upper(), a)))


'''
=======================fliter=======================
filter: It filter based function return true false
filter(function, name, iterator)
a = [1,2,3,4,5,6,7]

def show(a):
    return a%2!=0
v= filter(show, a)
print(list(v))


using lambda
d = lambda a : a%2 == 0
v = filter(d,a)
print(list(v))

print(list(filter(lambda a : a%2==0,a)))
'''

# a = [11, 12, 13, 14, 15]
# def apple(a):
#     return a%2==0
# v = filter(apple, a)
# print(list(v))

# print(list(filter(lambda a: a%2 ==0, a)))

#question number 
# a = [1,2,3,4,5,6,7,8,9]
# def num (a):
#     return a%3==0
# v = filter(num, a)
# print(list(v))

# print(list(filter(lambda a : a%3==0, a)))


'''
=====================Reduce===============
less used
from functiontools import reduce
a = [1, 2, 3, 4, 5] 
def show(x, y):
    return x+y

v = reduce(show, a)
'''
# from functools import reduce
# a = [1, 2, 3, 4, 5] 
# def show(x, y):
#     return x+y

# v = reduce(show, a)
# print(v)