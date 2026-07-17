# Encapsulation => The main idea of encapsulation is data hiding
# To hide the data, we use __ as prefix
# The hidden data can be accessed from inside the class only
# Cannot be accessed from outside the class. Even its object cannot access it


class Credentials:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
        self.abc = self.__password 
        
    def __reset_password(self, old_password, new_password):
        if old_password == self.__password:
            print(f"Old password = {self.__password}")
            self.__password = new_password
            print(f"New password = {self.__password}")
        else:
            print("Old password donot match")
            
    def abc2(self,old_password, new_password):
        self.__reset_password(old_password, new_password)
        
# while True:
#     choice = input("Enter 'exit' to exit else the program will run: ")
#     if choice == 'exit':
#         break
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
    
#     username = Credentials(username, password)
    
#     choice = input("DO you want to reset password?(y/n):")
#     if choice == 'y':
#         old_password = input("Enter old password: ")
#         new_password = input("Enter new password: ")
#         username.reset_password(old_password, new_password)
#     else:
#         break
    
ujjwal = Credentials("Ujjwal","Ujjwal123")
ujjwal.abc2("Ujjwal123","Ujjwal@123")

_name = "Ujjwal Neupane"
print(_name)