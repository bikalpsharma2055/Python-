# Constructors and decorators

# Constructors => Constructor is a special kind of method that runs automatically when an object 
# is created
# There is only one constructor and that is __init__
# Constructor is mainly used to create the object attributes

# class Students:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
        
#     def display(self):
#         print(f"Name = {self.name}")
#         print(f"Age = {self.age}")
#         print(f"Marks = {self.marks}")
#         print()
        
# s1 = Students("Ujjwal",28,98.5)
# s1.display()

# s2 = Students("Ram",27,96)
# s2.display()

# s3 = Students("Laxmi", 25, 99)
# s3.display()


# Decorators
# Decorators is a special kind of function that takes function as an argument
# And helps in modifying the received function without changing its original code
# A decorator always has a nested function
# The modification of the received function is handled by the nested function
# The decorator returns the nested function
# To use a decorator, we need to write @decorator_name just above the function

# def my_decorator(func):
#     def wrapper():
#         print("Ujjwal Neupane")
#     return wrapper


# @my_decorator
# def hello():
#     print("Hello I am ujjwal Neupane")
    
# hello()

# We will be using 2 decorators: staticmethod, abstractmethod

# class Students:
#         def __init__(self, name, age, marks):
#                 self.name = name
#                 self.age = age
#                 self.marks = marks

#         def display(self):
#                 print(f"Name = {self.name}")
#                 print(f"Age = {self.age}")
#                 print(f"Marks = {self.marks}")
#                 print()
                
#         @staticmethod
#         def hello():
#             print("Hello world")
            
#         @staticmethod
#         def hi():
#             print("Hello this is Ujjwal Neupane from Kathmandu")
            
# s1 = Students("Ujjwal",28,96)
# s1.hello()
# s1.hi()


# There are 4 pillars of OOP
# 1. Inheritance => The main idea of inheritance is the child class can access the properties of Parent class
#       1. Single Inheritance => One child class inherita from one parent class
#       2. Multiple Inheritance => One child class inherits from multiple parent classes
#       3. Multilevel Inheritance => Child inherits from parent, parent inherits from grandparent
#           So ultimately, child can access the properties of grandparent class also

# 2. Encapsulation => The main idea of encapsulation is data hiding
#       To hide the data, __ should be used as a prefix in attribute or method name
# The hidden data cannot be accessed from outside the class but can be accessed from inside the class
# Even the object of a class cannot access the hideen data

# 3. Polymorphism => Same property different behaviour according to the class
    # print(5+10)
    # print('5'+'10')
    
# 4. Abstraction => Showing that is needed hiding the implementation details
# @abstractmethod