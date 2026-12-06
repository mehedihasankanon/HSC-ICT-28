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

print("Welcome to HSC-ICT-28 Calculator Program!")
print("-----------------------------------------")
print("select an operation:") # -> doable now

print("1. Addition\n2. Subtraction")

option = int(input("Option Number: "))

""" 
    Flow: 
    1. jodi we select 1, tahole we need to: add
    2. jodi we select 2, we need to: subtract

"""

# the solution: if-else statement!


if option == 1:
    # we selected option 1!
    a1 = int(input("enter first num: "))
    a2 = int(input("enter second num: "))
    
    print(a1 + a2)
else:
    # we selected option 2 -> sub
    a1 = int(input("enter first num: "))
    a2 = int(input("enter second num: "))
    
    print(a1 - a2)
    
"""
    bucket list:
        1. if-else statement execution sequence
        2. multiple same commands repeated -> solved
        3. print -> your ans is "...."
"""