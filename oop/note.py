'''
===========OOP============
conditional: making decision
loop: reuser(write code on time , user multiple)
opp: it organize code in real world

programming paradigms: the process of solving problem

1. procedural programming: Top ----> down
eg: variable, if, loop, function

2. Function programming
print(list(filter(lambda a: a%2==0, a)))

3. declarative programming: it focus on what do achieve not how():
list comrehension [i for i in a if condition]


4. OOP: Real world modeling
object oriented programming
it organize code in class and object
----it map in real world entities

car(attribute): speed,model, color
feature(method) : break,start, stop

python use class and object to represent oop
class: blueprint of object, template of creating object
object: instance of class


class: it is group of attribute and method

1.attribute: it represent variable that contain data
2.method: it is similar function that perform some task

self:- pointer to show the current object.


'''
#### SYNTAX ######
'''
class ClassName:
    block of code

ob=ClassName()
ob2=ClassName()
'''
                     #example code
# class Student:
#     def __init__(self):
#         self.name="Rohan"
#         self.age=22
    
#     def show(self):
#         print(f"hello this is me {self.name}, my age is {self.age}")
# ob=Student()
# ob.show()


#example -2
# class Student:
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
    
#     def show(self):
#         print(f"hello my name is {self.name}, my age is {self.age}")
# r1=Student("sujan", 55)
# r2=Student("rohan", 20)

# r1.show()

# class Shop:
#     def __init__(self, product_name, qty, price):
#         assert qty>0, f"{qty} cannot be in negative"
#         assert price>0, f"{price} cannot be in minus"
#         self.product_name=product_name
#         self.price=price
#         self.qty=qty

#     def total_price(self,discount):
#         print(f"Your product is {self.product_name} and total price is Rs {self.qty*self.price-discount} ")

# book=Shop("book", 10, 400)
# pen=Shop("pen", 10, 20)
# pen.total_price(30)

# class Circle:
#     def __init__(self, radius):
#         self.radius=radius
        
    
#     def area(self):
#         print(f"the area is{3.1415*self.radius**2}")
#     def perimeter(self):
#         print(f"the perimeter is {2*3.1414*self.radius}")

# cal = Circle(14)
# cal.area()
# cal.perimeter()
        


        