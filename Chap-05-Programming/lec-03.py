import time

# test whether a = b * (a // b) + (a % b)

# a = -34
# b = -5
# c = b * (a // b) + (a % b)

# print(f'a = {a}, b = {b}, c = {c}')

# google -> python integer division, modulo operator -> what do they return
# don't use AI
# 


"""
    task: generate a program that takes in a binary number and 
    checks if the count of zeros is greater than 2 and the count 
    of 1s is less than 5
"""

# new concept -> LOOPs


# [2,5] -> 2,3,4,5
# [2,5] -> an "array"/"list" -> contains the elements 2 and 5


# simple for loop
# for i in range(10,2,-3): # 2,4,6,8,10
#     # loop body
#     print(f'i = {i}')
#     time.sleep(0.5)
#     # jotokkhon porjonto -> loop break er condition true na.
#     # totokkhon porjonto run korbe
    
# # C -> for(int i = 0; i < n; i++)
# print('loop end')

# string slicing -> [::-1]


"""

    we call these docstring -> used for documentation
    
    but we can use these for comments nonetheless


"""

""" lists """

aa = [] # aaa is now an empty list

# aa[0] = ? -> this is an error. because aaa is empty
# aa[0] -> first element of aaa. this is not available now

print(aa)

# append an element to a list -> append means add to the back
aa.append(3)

print(aa)

aa.append(5)

print(aa)


""" tuple """

# a tuple is a list
# a tuple cannot be changed after declaration 