# Polymorphism 
# The main idea of polymorphism is same property different behaviour according to the class

# print(5+10)
# print('5'+'10')

# class Man:
#     name = "Man"
    
#     def eat(self):
#         print("Man is eating pizza")
        
# class Dog:
#     name = 'Dog'
    
#     def eat(self):
#         print("DOg is eating bones")
        
# class Bird:
#     name = "Bird"
    
#     def eat(self):
#         print("Bird is eating grains")
        
# m1 = Man()
# d1 = Dog()
# b1 = Bird()

# print(m1.name)
# print(d1.name)
# print(b1.name)
# print()
# m1.eat()
# d1.eat()
# b1.eat()


# Abstraction
# The main idea of abstraction is to showing that is needed hiding the implementation details
# @abstractmethod
# 1. The Parent class should inherit from ABC (Abstract Base Class)
# 2. The Parent class should have atleast one abstractmethod
# 3. If both of the conditions satisfied, every Child class that inherits from Parent class 
# should have abstractmethod

from abc import ABC, abstractmethod

class Teacher(ABC):
    name = "Teacher"
    

    @abstractmethod
    def teaches(self):
        print(" I am a teacher")
        
class EnglishTeacher(Teacher):
    name = "English Teacher"
    
    @abstractmethod
    def teaches_english(self):
        print("I am Ujjwal Neupane")
        
    def teaches(self):
        print("DOne because the parent has teaches abstractclass")
        
class MathTeacher(Teacher):
    name = "Math Teacher"

    def teaches(self):
        print("I am Math Teacher")
        
e1 = EnglishTeacher()
e1.teaches_english()
print()
m1 = MathTeacher()
m1.teaches()

class GHI(EnglishTeacher):
    def teaches(self):
        print("teaches")
    
    def teaches_english(self):
        print("eng teaches")
        
aaa = GHI()
aaa.teaches()
aaa.teaches_english()