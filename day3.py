#data types in python
#int
#float
#string
#bool

#mutable and immutable

#mutable => can be changes after creation. original value changes
#immutable => cannot be change after creation, if we need to change we can do it by creating new object
#group datatype => those data types which consist of multiple elements
#string is also group data type


#List
#List is a mutable data type
#List is wrapped with big bracket
#list can consist of multiple elements of any data type

# Eg: 

#list1 = [1,2.2,True,"bikalp"]
#list is ordered data type
#print(list1)

#nested list

# list2 = [1,2,3,"bikalp","sharma", [1,2,3,4,5,"pandey","aaryal",44.4,5.4],(1,2,3)]
# print(list2[2::1])
# print(list2[-1])


#Tuple
#Tuple is a immutable data type
#Tuple is wrapped with () small bracket
#can consist of multiple elements of any dat type
#it is also a ordered data type

# Eg
#nested tuple

# tuple1 = (1,2,3,4,"bikalp","sharma",[1,2,"aaryal"],(4,4.5,55,"pandey")) 
# # print(tuple1)
# print(type(tuple1))

#set
#Set is also a mutable data type
#set is wrapped with {} curly brackets
#set cannot contain list, tuple, or other group data type including set itself except string
#set cannot contain duplicates
#set is unordered data type

# Eg

# set1 = {1,2,3,4,"bikalp","sharma",1,2,3,4}
# print(set1)


#dictionary

#Dictionary is also a mutable dta type but only values are mutable not keys
# it is wrapped with {}
#it is also an ordered data type
#it is a data type which contains=> key : value pair
# key : Always string
#Value = Can be any data type

# Eg

# student1 = {
#     "name" : "bikalp",
#     "age" : 27,
#     "Type" : "bit", 
#     "gpa" : 3.4
# }

# student2 = {
#     "name" : "sharma",
#     "age" : 27,
#     "Type" : "bca", 
#     "gpa" : 3.6

# }
# print(student1, student2)

#Nested Dictionary

# student = {
#     "name" : "bikalp",
#     "age" : 27,
#     "contact" : {
#         "email" : "bikalp@gmail.com",
#         "phone" : 4857485475,
#     },
#     "department" : ["bca", "bit", "bbs"],
#     "Gpa" : 3.3

# }

# print(student)

# student.update({"age": 26})
# print(student)

# a = dict({"set" : {3,3,34,4,4,5,6,7}})
# print(type(a))



#JSON = JavaScript Object Notation
#Jason is similar to Dictionary


# usernames = ["bikalp","sharma","aaryal","pandey"]

# check_username = input("enter your username to check if it exists: ")

# if check_username not in usernames:
#     print("It doesnt exists in list")
# else:
#     print("it exist in list")

