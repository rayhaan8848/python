'''
=====class: it is group of attribute and method==========

1.attribute: it represent variable that contain data
Type of attrible:
a. Instance variable   (those variable whose seperated copy 
   of the file is created  for every object)
   (it help to access instance variable)
b. class variable/ static variable
---> those variable whose single copy of file is created for every object


2.method: it is similar function that perform some task
type of method
a. instance method
b. class method
c. static method

example of instance varibale  (those variable whose seperated copy 
   of the file is created for every object)
class Student
    def __init--(self, name, age):
        self.name=name
        self.age=age

    def show(self): 
        print(f"my name is{self.name}")


ob=Student("rohan", 99)
ob.name="sujal"
ob.show()

ob2=Student("syam", 99)
ob2.show()

class varibale: those variable whose 
single copy of file created for every object


class Student:
    scho0l="AKSES" #class variable
    def __init__(self, name, age):
        self.name=name
        self.age=age

    @classmethod #class method: it is used acess class variable
    def show(cls):
        print(f"my school name is {scholl}")
    
    def display(self)
    print(f"{self.school}, {self.name}")

ob= Student("rohan", 99)
Student.school = United
ob.show


'''
# class Student:
#     school="AKSES" #class variable
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age

#     @classmethod #class method: it is used acess class variable
#     def show(cls):
#         print(f"my school name is {cls.school}")
    
#     def display(self):
#         print(f"{self.school}, {self.name}")

# ob= Student("rohan", 99)
# Student.scholl = "United"
# ob.show

# ob2=Student("syyog", 12)
# ob2.show()


'''# Foundation of python in oop
->Inheritance: A class that inherit all 
method and attribute from another class
-> creating new class from existing class
-> parent class: base class
-> child class: devived class


1. single inheritance
2. single level inheritance
3. multiple inheritance
4. herirachical inheritance
5. hybrid

single inheritance

class A():
    def show(self):
        print("this is feature one")

class B(A)
    def show2(self):
       print("this is feature two")

ob=B()
ob.show2()
ob.show3()


=========single level (multiple-level)===========
class A():
    def show1(self):
        print("this is feature one):

class B(A):
    def show2(self):
        print("this is feature two")

class C(B)
    def show3(self):
        print("i have feature 3")

ob=C()
ob.show3()
ob.show2()
ob.show1()

=========Multiple inheritance(mixing)=============
class A():
   def show1(self):
       print("This is feature one")

class B()
    def show2(self)
    print("This is feature two")

class c(A, B):
    def show3(self):
        print("I have feature 3")

ob=C()
ob.show3()
ob.show2()
ob.show1()

========hierachical inheritance=============
class A():
    def __init__(self):
        self.name="Rohan"
    def show1(self):
        print("this is feature one")
class B(A):
    def show2(self):
       print("this is feature two")
class C(A):
    def show3(self):
       print("i have feature 3")
ob=B()
ob.show2()
ob.show1()
    
   

       





'''
