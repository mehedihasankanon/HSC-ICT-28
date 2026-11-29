"""
    -> requirements analysis
        1. addition
        2. subtraction
        --------------
        3. multiplication
        4. division
        5. modular arithmetic
        6. square root
        7. square
        8. cube root
        9. log

"""

# version 02

print("Welcome to HSC-ICT-28 Calculator Program!")
print("-----------------------------------------")
# print("select an operation") -> not doable yet
print("select one number to add: ")
a1 = int(input())
print("select another number to add: ")
a2 = int(input())
print(a1 + a2)


""" 
    version 01 failure:
    -> input() -> always string hishebe input ney
    soln: int(input()) -> called type-casting
    -> a1 + a2, when they are strings -> concatenate kore / jora lagay ektar pore arekta 

"""

"""
    version 02 failure:
    -> int(input()) -> integer input na hoile -> ekta error dey!
    soln: Error handling in Python

"""