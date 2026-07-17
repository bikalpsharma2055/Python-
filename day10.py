#Login register and Atm program


'''My Program'''

credentials = [{'username': 'bikalp', 'password': 'bikalp123', 'balance': 400}, {'username': 'sharma', 'password': 'sharma123', 'balance': 0}]


def atm_add(username):
    amount = int(input("Enter deposit amount: "))
    for i in credentials:
        if i.get('username') == username:
            curr_balance = i.get('balance')
            i.update({"balance" : curr_balance + amount} )

def atm_withdraw(username):
    
    amount = int(input("Enter withdraw amount: "))
    for i in credentials:
        if i.get('username') == username:
            if i.get("balance") >= amount:
                curr_balance = i.get('balance')
                i.update({'balance' : curr_balance - amount})
            else:
                print("Not enough balance")

def register():
    username = input("Enter your username: ")
    for i in credentials:
        if i['username'] == username:
            print("Username already Exists. Please Try another Username.")
            return

    password = input("Enter your password: ")
    dict_credentials = {
        "username" : username,
        "password" : password,
        "balance" : 0
    }


    credentials.append(dict_credentials)
    print("Registration Successful")
    print(credentials)

def login():
    is_login = False
    username = input("Enter your username: ")
    password = input("enter your password: ")
    for i in credentials:
        if i['username'] == username and i['password'] == password:
            is_login = True
            print("Login Successful")
            while True:
                choice = input("Enter '1' to add balance, Enter '2' to withdraw balance, Enter '3' to view balance, Enter 4 to exit: ")
                match choice:
                    case '1':
                        atm_add(username)
                    case '2': 
                        atm_withdraw(username)
                    case '3':
                        for i in credentials:
                            if i.get("username") == username:
                                print(f"Available Balance => {i['balance']}")
                    case "4":
                        print("Thank You For Using this Atm")
                        break
                    case _:
                        print("Invalid Input")
    if not is_login:
        print("Username or Password Doesn't Match")









while True:
    choice = input("Enter '1' for registration, Enter 2 for login, Enter 3 to exit")
    match choice:
        case '2':
            login()
        case '1':
            register()
        case '3':
            print("Thank you... Program Exited Successfully")
            break
        case _:
            print("Invalid Output")
