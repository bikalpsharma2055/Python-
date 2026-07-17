'''Exception Handling'''
# Error Can be handled by using 3 Keyword => try, except, finally

# try: 
# We Write the code that may arise the error in try block

# If error arise in try block : then except block will execute
# else: try block will execute
# finally wil be executed anyways, either if error arise or not 

# list1 = [i+2 for i in range(10)]
# print(list1)

# print(list1[11])

#General Error handling
# Only in except

list2 = [i+2 for i in range(10)]
print(list2)

try: # Try never comes alone
    # Try should have either except or finally
    print(list2[5])
except:
    print("An error occured")
finally:
    print("This is executed anyways...")