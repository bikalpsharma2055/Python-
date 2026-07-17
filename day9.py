# Login register using username and password


# credentials = []



# def register():
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
#     creds = {username:password}
#     credentials.append(creds)
#     print("Congratulations!!! Registered Successfully")
#     print(credentials)

# def login():
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
#     for i in credentials:
#         if username in i and i.get(username) == password:
#             print(f"Welcome Back {username}, Login Successful")
#             break
#     else:
#             print("Invalid Credentials!!!")



# while True:
#     choice = input("Enter '1' for registration, Enter '2' for login, Enter '3' to exit")
#     match choice:
#         case '1':
#             register()
#         case '2':
#             login()
#         case '3':
#             print("Program exited successfully")
#             break
#         case _:
#             print("Invalid Input")




credentials = [{'bikalp': 'bikalp123'}, {'sharma': 'sharma123'}]
atm = []



def add_balance():
    amount = int(input("Enter the amount you want to Add: "))
    atm.append(amount)
    print(f"${amount} added succesfully")

def withdraw_balance():
    amount = int(input("Enter the amount you want to withdraw: "))
    if amount in atm:
        print("Amount Withdrawn Successfully")
    else:
        print("Not enough balance")

def view_balance():
    print(atm)




def register():
    username = input("Enter your username: ")
    for i in credentials:
        if username in i:
            print("Username already exists")
            return
    password = input("Enter your password: ")
    creds = {username:password}
    credentials.append(creds)
    print("Congratulations!!! Registered Successfully")
    print(credentials)

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    for i in credentials:
        if username in i and i.get(username) == password:
            print(f"Welcome Back {username}, Login Successful")
            
            while True:
                choice = input("Enter '1' to add balance, Enter '2' to withdraw balance, Enter '3' to view balance, Enter 4 to exit: ")
                match choice:
                    case '1':
                        add_balance()
                    case '2':
                        withdraw_balance()
                    case '3':
                        view_balance()
                    case '4':
                        print("Thank you for using this Atm?")
                        break
                    case _:
                        print("Invalid Input")
            break
    else:
            print("Invalid Credentials!!!")



while True:
    choice = input("Enter '1' for registration, Enter '2' for login, Enter '3' to exit: ")
    match choice:
        case '1':
            register()
        case '2':
            login()
        case '3':
            print("Program exited successfully")
            break
        case _:
            print("Invalid Input")

