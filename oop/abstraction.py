from abc import ABC, abstractmethod
class Car():
    @abstractmethod
    def starts(self):
        pass

    @abstractmethod
    def run(self):
        pass

    def hi(self):
        print("hello car run")

class bike(Car):
    def run(self):
        print("bike is ready!")
    def hi(self):
        print("hello hello mf")

ob=Car()
ob.run()
ob.hi()
