#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Create one module named as Arithmetic which contains 4 functions as Add(), Sub(),
#    Mult() and Div(). All functions accept two numbers and perform the operation.
#    Write one python program which calls all the functions from Arithmetic module
#    by accepting the parameters from user.

# Arithmetic.py
def Add(no1, no2):
    return no1 + no2

def Sub(no1, no2):
    return no1 - no2

def Mult(no1, no2):
    return no1 * no2

def Div(no1, no2):
    return no1 / no2

# Client file (same folder as Arithmetic.py):
#     import Arithmetic
#     no1 = int(input("Enter first number : "))
#     no2 = int(input("Enter second number : "))
#     print(Arithmetic.Add(no1, no2), Arithmetic.Sub(no1, no2))
#     print(Arithmetic.Mult(no1, no2), Arithmetic.Div(no1, no2))


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: * * * * *     (5 rows of 5 stars)

def SquareOfStars(no):
    for row in range(no):
        for col in range(no):
            print("*", end=" ")
        print()


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts one number from user and returns its factorial.
#    Input: 5     Output: 120

def Factorial(no):
    result = 1
    for i in range(1, no + 1):
        result = result * i
    return result


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number from user and returns addition of its factors.
#    Input: 12     Output: 16  (1+2+3+4+6)

def SumFactors(no):
    total = 0
    for i in range(1, no // 2 + 1):
        if no % i == 0:
            total += i
    return total


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts one number from user and checks whether number is prime or not.
#    Input: 5     Output: It is Prime Number

def ChkPrime(no):
    if no < 2:
        return False
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True


#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: * * * * *
#            * * * *
#            * * *
#            * *
#            *

def ShrinkingStars(no):
    for row in range(no, 0, -1):
        for col in range(row):
            print("*", end=" ")
        print()


#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: 1 2 3 4 5     (5 rows of 1 2 3 4 5)

def RepeatedNumbers(no):
    for row in range(no):
        for col in range(1, no + 1):
            print(col, end=" ")
        print()


#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: 1
#            1 2
#            1 2 3
#            1 2 3 4
#            1 2 3 4 5

def GrowingNumbers(no):
    for row in range(1, no + 1):
        for col in range(1, row + 1):
            print(col, end=" ")
        print()


#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a program which accepts number from user and returns number of digits in that number.
#    Input: 5187934     Output: 7

def CountDigits(no):
    count = 0
    while no > 0:
        count += 1
        no = no // 10
    return count


#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. Write a program which accepts number from user and returns addition of digits in that number.
#     Input: 5187934     Output: 37

def SumDigits(no):
    total = 0
    while no > 0:
        total += no % 10
        no = no // 10
    return total


def main():
    no = int(input("Enter number : "))

    SquareOfStars(no)
    print("Factorial is :", Factorial(no))
    print("Addition of factors is :", SumFactors(no))

    if ChkPrime(no):
        print("It is Prime Number")
    else:
        print("It is not a Prime Number")

    ShrinkingStars(no)
    RepeatedNumbers(no)
    GrowingNumbers(no)
    print("Number of digits is :", CountDigits(no))
    print("Addition of digits is :", SumDigits(no))


if __name__ == "__main__":
    main()
