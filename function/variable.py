'''
------------variables------------
variable: container which is used to store value

type of variable
local variable: which lies inside the function
golbal variable: which lies outside the fucntion

example
course= "django"
def show()
course= "data science"
print("inside function", course)


a = 12
def show():
    x=23
    print("local variable calling insde function", x)
    print("global variable callling insde function",a)
show()
print("outside function global variable", a)


a=12
def show():
global a
a=a+2
print(a)
show()
'''

a = [1, 11, 22, 33]
s = 0
def summation():
    global s
    for i in a:
        s +=i
    print(s)
summation()

    