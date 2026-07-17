#File Handling
#How to Handle Files sFromPython Code

#File Handling Flow
# 1. Open the File => file = open ('file path', mode)
# 2. Perform Operation(r, w ,a)
# 3. Close the file
# During Opening the file, we need to add the mode of opening the file
# read mode => r
# write mode => w
# append mode => a

# If we open a file in read mode, we can only read content from a file.
# content = file.read()

# We can only write string and JSON in a file 
# and While reading the file, it returns in string or JSON 

# file = open("abc.txt", 'w')
# file.write("sfjhgbesfghesufghesf")
# file.close()

# If a file is opened in write mode but file doesnot exist,
# Python creates a new file
# If a file is opened in write mode, it removes the previous content and 
# only adds the new content

# file = open("abc.txt", 'r')
# content = file.read()
# print(content)
# file.close()

# If s file id opened in read mode, but file doesnot exist it throws an error

# file = open('abc2.txt', 'a')
# file.write("This is a test file.")
# file.close()


# file = open('abc.txt', 'a')
# file.write("This is a test file.")
# file.close()


'''Write and Create file(if file does not exits)'''
# file = open("abc.txt", 'w')
# file.write(" "+"Hello This is test file"+" ")
# file.close()

'''Append and create file(if file does not exist)'''
# file = open('abc.txt', 'a')
# file.write(" "+"Hello this is append"+" ")
# file .close()

'''Reading a file(it cannot create new files)'''
# file = open("abc.txt", "r")
# content = file.read()
# print(content)
# file.close()

import json
# json.dumps(dictionary) => converts dictionary to json
# json.loads(json) => Converts json to dictionary

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your Password: ")
    
    if method == "register":
        dict_cred = {username:password}
        json_cred = json.dumps(dict_cred)
        file = open('credentials.txt','a')
        file.write(json_cred + "-")
        file.close()
    
    else:
        file = open('credentials.txt','r')
        content = file.read()
        file.close()
        list_cred = content.split("-")
        for i in list_cred:

            if i != "":
                dict_i = json.loads(i)
                if username in dict_i and dict_i[username] == password:
                    print("Login successful")
                    break
        else:
            print("Invalid Credentials")




while True:
    choice = input("Enter 1 for registration, Enter 2 for login, Enter 3 to exit: ")
    match choice:
        case '1':
            operation("register")
        case '2':
            operation("login")
        case '3':
            print("Thank you..")
            break
        case _:
            print("Invalid Input")


