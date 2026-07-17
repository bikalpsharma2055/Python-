# ARGS KWARGS
# Types of arguments
# 1. Positional arguments(args) => The parameters receives the arguments based on their position
# represented by *
# 2. Keyword arguments(kwargs) => We provide the arguments in key value pair
# represented by **

# Eg of Positional Arguments
# def diff(a,b):
#     return a-b

# print(diff(10,5))

# Eg of keyword arguments

# def diff(a,b):
#     return a-b

# print(diff(b=10,a=5))
# print(diff(a=5, b=10))


# def abc(*args, **kwargs):
#     print(f"Args = {args}")
#     print(f"Kwargs = {kwargs}")


# abc(1,2,3,4,5,6,7,8,9,10, 'Ujjwal', a=5,b="10", c=[1,2,3,4,5], d="Neupane")




# lambda, map, reduce, filter, zip

# lambda => The type of function in one line
# lambda keyword is used to define a lambda function
# lambda is considered as nameless function, because we dont need its name while defining a lambda function
# lambda parameters:operation
# sum = lambda x,y:print(x/y) if y!=0 else "Cannot divide by 0"
# sum(5,10)

# map => map(function, group_data_type) 
# map function applies the received function to each element of group data type
# list1 = [1,2,3,4,5]
# result = list(map(lambda x:x**2, list1))
# print(result)

# filter => filter(function, group_data_type)
# the function should not operate but should have a condition
# The filter function filters the elements of group data type based on the condition
# list1 = [1,2,3,4,5]
# def filter_group(list1):
#     filtered_list = []
#     for i in list1:
#         if i >= 3:
#             filtered_list.append(i)
#     return filtered_list
        
# result = filter_group(list1)
# print(result)
# print()
# result = list(filter(lambda x: x>=3, list1))
# print(result)


# reduce(function, group_data_type) => reduce the group data type into a single value
# redeuce should be imported from functools

# from functools import reduce
# list1 = [1,2,3,4,5]

# result = reduce(lambda x,y:x+y, list1)
# print(result)

# zip(list1, list2, list3) => zip is used to combine the received list in tuple
list1 = ["Ujjwal","Ram","sita"]
list2 = ["Maths","Science","COmputer"]
list3 = [89,95,96,97]

result = list(zip(list1, list2, list3))
print(result)