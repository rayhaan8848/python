'''
=================Exception_Handling=======================

The process of handeling unexpectdeven when program is running/.
syntax:

Try: 
    block of code
except:
    error_message

'''
'''
try:
    def show():
       print("hell0 sipalaya")
       print("2" + 2)
    
    show()
except:
   print("some error occur")

print("some important code is here")

'''

'''
Tpye error
compile time error: SyntaxError, IndentationError
run time error: Type Erroe, IndexErroe, ZeroDivisionError, ValueError
Logical error
'''

'''
try:
    def show(a,b):
        print(a+b)
        print("sujan"[20])
        print(int("sujan"))
    show(2, "2")

except IndexError:
    print("this is index erroe, your string index out of range")
except IndexError:
    print("Different type cannot be add")
except TypeError:
    print("some error occur")

'''

# try:
#     def show(a, b):
#         if b<0:
#             raise ValueError(f"{b} cannot be less than zero")
#         print(a+b)
#         print("rohan"[20])
#     show(2, -4)

# except Exception as ex:
#     print("Error: ", ex)


    

# try:
#     name = input("Enter your Name")
#     age = int(input("Enter your Age"))
    
#     if len(name)<4:
#         raise ValueError("Name must be at least 4 characters")
#     if age < 0:
#         raise ValueError("age cannot be less then zero.")

#     print("Name:", name)
#     print("Age:", age)

# except ValueError as suyog:
#     print("Error:", suyog)


# try:
#     def user():
#         name = input("Enter your Name")
#         age = int(input("Enter your Age"))

#         if len(name)<5:
#             raise ValueError("Name cannot be less than 4 car")
#         if age < 0:
#             raise ValueError("age cannot be in zero")
        
#         print(f"Your name is {name}")
#         print(f"Your age is {age}")
#     user()
# except Exception as a:
#     print("Error:", a)

'''
===============finally:always executed===============
example

def show():
    try:
        print("Hello sipayalya")
        return 1

    except:
        print("error occur")
    finally:
        print("IMP codes")
show()

'''
def show():
    try:
        print("Hello sipayalya")
        return 1

    except:
        print("error occur")
    finally:
        print("IMP codes")
show()


        

        
    
    
