#match case
#The variable is matched with the values in case

#Syntax

'''
variable = "value"

match variable:
    case "value1":
        code to be executed
    case "value2":
        code to be executed
    case "value3":
        code to be executed
    case "value4":
        code to be executed
'''

# num1 = int(input("enter first number : "))
# num2 = int(input("enter second number: "))

# task = input("Enter '+' for adiition \n Enter '-' for substraction \n Enter 'x' for multiplication \n Enter '/' for division")

# match task:
#     case "+":
#         print(f"{num1} + {num2} = {num1 + num2}")
#     case "-":
#         print(f"{num1} - {num2} = {num1 - num2}")
#     case "/":
#         print(f"{num1} divide {num2} = {num1 / num2}")
#     case "x" | "X":
#         print(f"{num1} X {num2} = {num1 * num2}")
#     case _:
#         print("Invalid Syntax")



#Login register using match 

# usernames = ["hari","shyam","Ram"]

# choice = input("Enter '1' for registration and Enter '2' for login")
# username = input("Enter your username: ")

# match choice:
#     case "1":
#         usernames.append(username)
#         print("registered successfully")
#         print(usernames)
#     case "2":
#         if username in usernames:
#             print("login successfull")
#         else:
#             print("invalid username")
#     case _:
#         print("invalid input")


#Loops

#Loops are user when we need to execute same block of code repeatedly
#DRY => Do not Repeat Yourself


#There are 2 types of loops in python
#For Loop => for loop is used when we know the start and stop condition
#iterator is a variable that stores the value of current loop
#iterable is a group data type
#iteration => One complete cycle of loop
#Styntax
'''
 for iterator in iterable
    code to be executed
 
 '''
# list1 = ["bikalp","sharma","ram",1,2,3]
# for i in list1:
#     print(i)
# list1 = {
#     "name" : "bikalp",
#     "age" : 27,
#     "marks" : 97.6
# }

# for i in list1:
#     print(i)


# for i in list1:
#     print(i," => ", list1.get(i))
#     print(f"{i} => {list1.get(i)}")



#While Loop => While loop is used when we dont know the start and stop condition









