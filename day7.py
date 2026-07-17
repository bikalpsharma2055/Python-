#List Comprehension
# Writing The for Loop or if else inside the list

'''Trying to fill 0 to 100 in list manually'''
List1 = [0,1,2,3,4,5,"....."] #it,ll take unnessesary time 

'''for this we can use list comprehensions'''
'''it is a way to add for loop and if else in list'''

'''how to put 0 to 100 in a list using list comprehension'''

# list2 = [i for i in range(101)]

# print(list2)

'''putting 100 to 0'''

# list3 = [i for i in range(100,-1,-1)]
# print(list3)

'''i is variable which we want to iterate'''
'''we can put anything in i to iterate'''

# list5 = ["hello world" for i in range(100)]
# print(list5)
# name = input("enter your name: ")

# list4 = [name for i in range(0,5) ]

# print(list4)


'''putting if else in list'''

# even = [i for i in range(101) if i % 2 == 0]
# print(even)


# even_odd = ["even" if i % 2 == 0 else "odd" for i in range(101)]
# print(even_odd)


# While Loop => while loop is used when we dont know the start and end value

'''
while condition:
    block of code

'''
#Biggest thing to note:
#Infinite loop can be created from while loop

# a = 10
# while a > 0 : 
#     print("hello world")
#     a -= 1

#Break and continue
#They can only be used inside the loop

#break
# when break encounters, it exits the loop


# for i in range(5):
#     if i == 3:
#         print("Break encountered")
#         break
#         print(i)

#     else:
#         print(i)


#Continue
#When continue encounters it skips the current iteration and moves to next iteration


# while True:
#     choice = input("Enter + for adiition \nEnter - for subtraction \nEnter exis to exit: ")
#     if choice == "exit":
#         print("Thank You")
#         break
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     match choice:
#         case "+":
#             print(f"addition: {num1 + num2}")
#         case "-":
#             print(f"Subtraction: {num1 - num2}")
#         case _:
#             print("Invalid Input")


# Login register using username in a list

# username = []

# while True:
#     choice = input("Enter '1' for registration, Enter '2' for login, Enter '3' to exit:  ")

#     if choice == '1':
#         user = input("enter your username: ")
#         username.append(user)
#         print("Registered successfully")
#     elif choice == '2':
#         user = input("enter your username: ")
#         if user in username:
#             print(f"Welcome {user} Login Successful")
#         else:
#             print("Username not Found")
#     elif choice == '3':
#         print("Program Exited Sucessfully")
#         break
#     else:
#         print("Invalid Input")






