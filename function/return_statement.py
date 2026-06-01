'''
return statement uesd inside the function
send calue back to the place where it was called
point to know
1: send value back the caller
2: end the function execution
3: return statement give none when expression is null
4: it can return multiple value
'''

# def show(a,b):
#     return a+b, a-b

# summation, sub = show(2, 3)
# print(summation, sub)


# def avg(a, b):
#     return (a+b)/2
# c = avg(4, 8)
# print(f"the avf is {c}")


def avg(a, b):
    return(a+b)/2

c = avg(int(input("enter")),int(input("enter the value")))
print(f"the avf is {c}")
