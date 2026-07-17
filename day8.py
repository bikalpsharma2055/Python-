# Functions

# Function is a block of code that performs a specific task
# Function helps in code structure maintaining and helps in code reusability
'''
def keyword is used to create a function
syntax: 

def function_name(parameters):
    code to be executed

'''

#By only defining or creating the function do not work, we also need to call a function
#Function_name(arguments)


# Parameters => The variable that receives the arguments
# Arguments => The values the we send to the function

# def sum(a,b):
#     print(a + b)

# sum(1,2)

'''Types of functions'''

# 1. Built-in Functions
# Thoes functions that are pre built in python
# EG =>: print(), input(), int(), type()

# 2. Userdefined Functions
# Those functions defined by the programmers
# EG: the sum() function we created on line 21

#Global variables and local variables 

# => Global variables are variables that are defined outside the function
# = Local variables are variables that are defined inside the function 


# def show(num1,num2,name,age):
#     print(num1)
#     print(num2)
#     print(name)
#     print(age)
# show(1,2,"bikalp",22)


# Returnable and Non-Returnable functions

'''Returnable function'''
# The function that returns a value
#To return a value it uses return keyword

'''Non returnable function'''
#The Function that do not return any value


# institute = "mindrisers"
# def abc(num1, num2):
#     return f"{institute} => {num1 + num2 }"
#     return num1 + num2

# return keyword always returns string or value
# return keyword returns value from where function is being called 


# result = abc(33,4)
# print(result)
# print(abc(15,20))



#Calculator program using loop and function


# def calc(operation):
#     num1 = int(input("enter your first number: "))
#     num2 = int(input("enter your second number: "))
#     if operation == 'add':
#         print(f"Addition => {num1 + num2}")
#     elif operation == "sub":
#         print(f"Subtraction => {num1 - num2}")
#     else:
#         print("Invalid Input")



# while True:
#     choice = input("Enter '1' for adiition, Enter '2' for subtraction, '3' to exit:  ")
#     match choice:
#         case '1':
#             calc("add")
#         case '2':
#             calc("sub")
#         case '3':
#             print("Thank You")
#             break
#         case _:
#             print("Invalid Input")

#Login register using usenames only in function

usernames = []

def login():
    user = input("Enter your user name: ")
    if user in usernames:
        print(f"Welcome {user} Login Successful")
    else:
        print("Login Failed")

def register():
    user = input("Enter your username: ")
    usernames.append(user)
    print(f"Contratulations {user} Registration Sucessful")



while True:
    choice = input("Enter '1' for registration, Enter '2' for login, Enter '3' to exit: => ")
    if choice == '1':
        register()
    elif choice == '2':
        login()
    elif choice == '3':
        print("Program Exited successfully")
        break
    else:
        print("Invalid Input")



