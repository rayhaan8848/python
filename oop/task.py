# Question number one
# class Student:
#     def __init__(self, name, age, roll):
#         self.name=name
#         self.age=age
#         self.roll=roll
#     def show(self):
#         print(f"Hello {self.name}, Your age is {self.age}, and roll is {self.roll}")

# ob=Student("rohan", 22, 21)
# ob.show()

#question number two
# class School_name:
#     school="AkASES"
#     def __init__(self, name):
#         self.name=name
    
#     def show(self):
#         print(f"your name is {self.name}")
#         print(f"Your school name is {School_name.school} ")

# student1=School_name("rohan")
# student2=School_name("Sujan")

# student1.show()
# student2.show()

# class School_name:
#     school = "AkASES"

#     def __init__(self, name):
#         self.name = name

#     @classmethod
#     def show(cls):
#         print(f"Your school name is {cls.school}")

#     def display(self):
#         print(f"{self.school}, {self.name}")


# st_1 = School_name("Rohan")
# st_2 = School_name("Sahil")

# st_1.display()
# st_2.display()

# School_name.show()

'''class School:
    def __init__(self, English, Nepali, Math):
        self.English=English
        self.Nepali=Nepali
        self.Math=Math
    
    def marks(self):
        print(f"{self.English+self.Nepali+self.Math /3} is the average number")

st_1=School(30, 40, 50)
St_2=School(44, 66, 100)
st_1.marks()
St_2.marks()'''

#Question no: 4
# class Student:
#     def show(self):
#         print("Hello i am parent class")
# class Science_student(Student):
#     def show2(self):
#         print("hi i am  child class")
# op=Science_student()
# op.show()
# op.show2()

#question number: 5
# class Person:
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
# class Student(Person):
#     def show1(self):
#         print("Student_name", self.name)
#         print("Student_age", self.age)

# class teacher(Person):
#     def show2(self):
#         print("Teacher_name", self.name)
#         print("Teacher_age", self.age)

# org=Student("rohan", 22)
# org.show1()
# org=teacher("saurav", 27)
# org.show2()

# class A():
#     def show(self):
#         print("This is me")

# class B(A):
#     def show(self):
#         print("this is you")
#         super().show()

# ob=B()
# ob.show()

'''06  
CLASSES. Rectangle Circle
SAME METHOD ON BOTH
area()
Polymorphism
Both classes must define an area() method.
Call the same method on different objects to demonstrate polymorphic behavior.
'''

# class Rectange():
#     def __init__(self, lenght, width):
#         self.lenght=lenght
#         self.width=width
#     def area(self):
#         print(f"the area of rectange is {self.lenght*self.width}")

# class Circle():
#     def __init__(self, radius):
#         self.radius=radius
#     def area(self):
#         print(f"the area of circle is {self.radius*self.radius}")
# def show(var):
#     var.area()

# show(Circle(6))
# show(Rectange(12, 12))


# # Question num 7
# class Email_noity():
#     def __init__(self):
#         pass







#question nmber 8

# class Book():
#     def __init__(self, title, auther):
#         self.title=title
#         self.auther=auther

# class Library():
#     def __init__(self):
#         self.books=[]
    
#     def



    





