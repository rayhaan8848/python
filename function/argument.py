'''
argument: a value pass to the function when it is called

type of argument:
positional argument
keyword argument
default argument
arbitrary argument
'''
'''
positional argument
def show(name, age):
print(f"my name is {name}")
print(f"my age is {age}")
show(88, "rohan")


keyword argument
ded show(name, age):
print(f"my name is {name}")
print(f"my age is {age}")
show(age=88, name="rohan")

default argument:

def show(name, age, school = "akases"):
print(f"my name is {name}")
print(f"my age is {age}")
print(f"my school name is {school}")

show("rohan",  90)
show("rohan", 88, "hilltop")



imp***
arbitary argument:
two types
 positional arbitary argument
 keyword arbitary argument


 # position arbitary argument : is is prefix with astriks(*)
 def show(*a):
 print(a)
 for i , j in a a.items():
 print("key", i)
 print("value", j)

 show(name="rohan", age=99, address="nepal", email="rayhaanakanxa@gmail.com")

def show(*args, **kwargs)

def show(*b, **a):
    print(b)
    print(c)
    for i, j in a.items():
    print("key", i)
    print("value", j)

show(1,2,3,4,5, name="rohan", age=99, height: 6)




'''
