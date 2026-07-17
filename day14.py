# OOP ( Object Oriented Programming )
# Everything is a class and object

# Class is a blueprint to create an object
# object is an instance of the class
# class is used to create a class

# class Student:
    # properties
    # Attributes => The variables defined inside the class
    # Methods => The functions defined inside the class
    
# class Student:
#     # Attributes
#     name = "Ujjwal Neupane"
#     age = 28
#     subjects = ["Computer","Maths"]
    
#     # Method
#     # The first parameter in method is always self
#     def display(self):
#         print(self)
#         print(f"Name = {self.name}")
#         print(f"Age = {self.age}")
#         print(f"Subjects = {self.subjects}")
        
# To create an object, We need to call the class
# s1 = Student()
# print(s1.name)
# print(s1.age)
# print(s1.subjects)

# print(s1)
# print()
# s1.display()

# print()
# print()
# s2 = Student()
# print(s2)
# s2.display()

# print()
# print()
# s3 = Student()
# print(s3)
# s3.display()


# Attributes 
# 1. Class Attributes => The attributes that do not change according to the object
# 2. Object Attributes => The attributes that changes according to the object

class Students:
    institute = "Mindrisers Institute"
    # Object attribute is always defines inside a method
    
    def set_info(self, name, age, course_taken):
        self.name = name
        self.age = age
        self.course_taken = course_taken
        
    def display_info(self):
        print(f"Name = {self.name}")
        print(f"Age = {self.age}")
        print(f"Course Taken = {self.course_taken}")
        print(f"Institute = {self.institute}")
        print()
        
ujjwal = Students()
ujjwal.set_info("Ujjwal",28,"Data Science")

ram = Students()
ram.set_info("Ram",28,"Python with DJango")

sita = Students()
sita.set_info("Sita",26,"Data Analytics")

ujjwal.display_info()
ram.display_info()
sita.display_info()

# Constructors and Decorators
# There are 4 pillars of OOP. What are they?

# Input a string from user
# display the string in dictionary by unique char as key and count as value
# "Ujjwal"
# {
#     "U":1,
#     "j":2,
#     "w":1,
#     "a":1,
#     "l":1
# }
# Input
"Hello, My name is Ujjwal Neupane"
# Output
"Neupane Ujjwal is name My Hello,"
