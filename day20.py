# Magic Methods in Python

# The methods that starts and ends from __
# And executes automatically under certain condition

# __init__ => It executes automatically when an object is created
# __str__ => It executes autimatically when an object is printed


# class Students:
#     college_name = "Mindrisers Institute"
    
#     def __init__(self, name, age, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender 
        
#     def display(self):
#         print(f"Name = {self.name}")
#         print(f"Age = {self.age}")
#         print(f"Gender = {self.gender}")
#         print(f"College Name = {self.college_name}")
        
#     def __str__(self):
#         # __str__ always returns a value
#         return f"{self.name} object is printed"
        
# s1 = Students("Ujjwal",28,"Male")
# s1.display()
# print()
# s2 = Students("SIta",26,"Female")
# s2.display()

# print()
# print()
# print(s1)
# print(s2)


# __add__
# class Number:
#     def __init__(self, number):
#         number = self.number
        
#     # def __add__(self, other):
#     #     return f"Addition = {self.number + other.number}"
    
# n1 = Number(10)
# n2 = Number(20)
# print(n1) # => n1.__add__(n2)


# class Addition:
#     def __init__(self, value):
#         self.value = value
        
#     def __add__(self, other):
#         # return f"Addition = {self.value + other.value}"
#         return "Ujjwal Neupane doing subtract"
    
#     def __str__(self):
#         return f"Object of Addition {self.value}"
        
# n1 = Addition(10)
# print(n1)
# n2 = Addition(20)
# print(n2)
        
# print(n1+n2)

# name = "Ujjwal"

# print(5+10)


# LMS 
# Login Register
# if login successfull, 
# 1. Add book
# 2. Remove book
# 3. Search book
# 4. View books


credentials = [{'username': 'Ujjwal', 'password': 'Ujjwal123'}, {'username': 'Ram', 'password': 'Ram123'}]

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method == 'register':
        # dict_cred = {username:password}
        dict_cred = {
            "username":username,
            "password":password
        }
        credentials.append(dict_cred)
        print(credentials)
    else:
        for cred in credentials:
            # if username in cred and cred['username'] == password:
            if cred['username'] == username and cred['password']== password:
                print("Login Successfull")
                break
        else:
            print("Login Failed")
        

while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit: ")
    match choice:
        case '1':
            operation('register')
        case '2':
            operation('login')
        case '3':
            print("Thank you...")
            break
        case _:
            print("Invalid input")