# Inheritance
# The main idea of inheritance is the child class can access the properties of Parent class



# SIngle Inheritance
# class Parent:
#     name = "Parent"
    
#     def display(self):
#         print("Displaying from Parent class")
        
# class Child(Parent):
#     pass
    # name = "CHild"
    
    # def display(self):
    #     print("Displaying from Child class")
        
# Property Overriding
# The child class has the same property that of Parent class
# The parent class properties only gets executed if the Child class donot have the property
        
# c1 = Child()
# print(c1.name)
# c1.display()

# The object of a class always searches the property in their own class


# Multiple Inheritance

class Parent1:
    pass
    # name = "Parent 1"
    
    # def display(self):
    #     print("Displaying from Parent 1")
        
class Parent2:
    pass
    # name = "Parent 2"

    # def display(self):
    #     print("Displaying from Parent 2")
        
class Parent3:
    pass
    # name = "Parent 3"

    # def display(self):
    #     print("Displaying from Parent 3")
        
class Child(Parent2, Parent1, Parent3):
    pass
    # name = "Child"
    
    # def display(self):
    #     print("Displaying from Child class")
        
# c1 = Child()
# print(c1.name)
# c1.display()
        
        
# MRO => Method Resolution Order
# MRO gives the order which class to visit next
# MRO is only for the class not for the object

# print(Child.mro())


# Multi level Inheritance

# class GrandParent:
#     name = "GrandParent"
    
#     def display(self):
#         print("DIsplaying from GrandParent")
        
# class Parent(GrandParent):
#     pass
#     # name = "Parent"
    
#     # def display(self):
#     #     print("DIsplaying from Parent")
        
# class Child(Parent):
#     pass
#     # name = "Child"
    
#     # def display(self):
#     #     print("DIsplaying from Child") 
        
# print(Child.mro())

# c1 = Child()
# print(c1.name)
# c1.display()

# super()
# super() allows to access the properties of Parent class from inside the child class
# super() also fallbacks from where super() was executed, after completion of Parent class method


# class A:
#     def display(self):
#         print("A")
#         for i in range(10):
#             print(i)
    
# class B(A):
#     def display(self):
#         super().display()
#         print("B")
    
# B1 = B()
# B1.display()


class A:
    def display(self):
            print("A")

class B(A):
    def display(self):
            super().display()
            print("B")
                
class C(A):
    def display(self):
        super().display()
        print("C")
        
class D(B, C):
    def display(self):
        super().display()
        print("D")
        
print(D.mro())

D1 = D()
D1.display()
