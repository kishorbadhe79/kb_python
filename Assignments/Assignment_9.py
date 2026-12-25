#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which contains one function named as Display() that prints "Jay Ganesh" on console.

def Display():
    print("Jay Ganesh")

Display()

# Also - function called from the main() at the end of the file 

#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
#    Input: 11 21     Output: 21 is greater

def ChkGreater(no1, no2):
    if no1 > no2:
        print(no1, "is greater")
    else:
        print(no2, "is greater")


value1 = int(input("Enter first number to check greater : "))
value2 = int(input("Enter second number to check greater : "))
ChkGreater(value1, value2)

# Also - function called from the main() at the end of the file 

#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts one number and prints square of that number.
#    Input: 5     Output: 25

def Square(no):
    return no * no

value3 = int(input("Enter number to find square : "))
print("Square is", Square(value3))

# Also - function called from the main() at the end of the file 


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number and prints cube of that number.
#    Input: 3     Output: 27

def Cube(no):
    return no * no * no

value4 = int(input("Enter number to find cube : "))
print("Cube is", Cube(value4))

# Also - function called from the main() at the end of the file 



#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
#    Input: 15     Output: Divisible by 3 and 5 

def CheckDivisible(no):
    if no % 3 == 0 and no % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

value5 = int(input("Enter number to check divisibility : "))
CheckDivisible(value5)

# Also - function called from the main() at the end of the file 




# ***-------------  ADDITIONAL COMMON FUNCTION CALL WITH STARTER ------------------*** #

# ALSO TRIED - to use starter function to execute all functions in sequence (AS PRACTICE) - mainly to use common input and avoid repeated code for multiple function calls

def main():

    print("COMMON FUNCTION CALL for EXECUTION STARTs")

    # for Answer 1 
    Display()

    # for Answer 2
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    ChkGreater(value1, value2)

    # Execution for Answer 3, 4 and 5
    value = int(input("Enter number : "))
    print("Square is", Square(value))
    print("Cube is", Cube(value))
    CheckDivisible(value)


if __name__ == "__main__":
    main()

