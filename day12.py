import json

def atm_func(method, username):
    amount = int(input("Enter the amount: "))
    if method == 'add':
        # add logic
        file = open("credential2.txt", 'r')
        content = file.read()
        file.close()
        # print(content)
        list_cred = content.split("-")
        backup = ""
        for i in list_cred:
            if i != "":
                dict_i = json.loads(i)
                if dict_i["username"]==username:
                    curr_balance = dict_i["balance"]
                    curr_balance += amount
                    dict_i.update({"balance":curr_balance})
                    print(f"Your balance is {dict_i["balance"]}")
                    backup += json.dumps(dict_i)+"-"
                else:
                    backup += json.dumps(dict_i)+"-"
                    
        file = open("credential2.txt","w")
        file.write(backup)
        file.close()
    else:
        # withdraw logic
        pass



def operation(method):
    username = input("Enter your username: ")
    password= input("Enter your password: ")
    if method == "registration":
        dict_cred = {
            "username":username,
            "password": password,
            "balance": 0                  
        }
        json_cred = json.dumps(dict_cred)
        file = open("credentials.txt",'a')
        file.write(json_cred + "-")
        file.close()
        print("Registration Successful")
    else:
        
        file = open("credentials.txt", 'r')
        content = file.read()
        file.close()
        list_cred = content.split("-")
        is_login = False
        for i in list_cred:
            if i != "":
                dict_i = json.loads(i)
                if dict_i['username'] == username and dict_i['password'] == password:
                    print("login sucessful")
                    is_login = True
                    while True:
                        choice = input("Enter 1 to add balance, enter 2 to withdraw balance, enter 3 to view balance, Enter 4 to  exit")
                        match choice:
                            case '1' :
                                atm_func("add", username)
                            case '2':
                                atm_func("withdraw", username)
                            case '3':
                                 file = open("credentials.txt", 'r')
                                 content = file.read()
                                 file.close()
                                 list_cred = content.split("-")
                                 for i in list_cred:
                                     dict_i = json.loads(i)
                                     if dict_i['username'] == username:
                                         cur_blc = dict_i['balance']
                                         print(f"Your Balance is {cur_blc}")
                                 
                            case '4':
                                print("Thank You")
                                break

                            case _:
                                print("Invalid Input")
        if not is_login:
            print("Invalid Credentials")





while True:
    choice = input("Enter 1 for registration, Enter 2 for login, Enter 3 for exit: ")
    match choice:
        case '1' :
            operation("registration")
        case '2': 
            operation("login")
        case '3': 
            print("Thank you")
            break
        case _:
            print("Invalid Input")