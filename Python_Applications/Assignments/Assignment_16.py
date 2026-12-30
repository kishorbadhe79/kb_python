#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which contains one function named as Fun().
#    That function should display "Hello from Fun" on console.

def Fun():
    print("Hello from Fun")


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which contains one function named as ChkNum() which accepts one number.
#    If number is even then display "Even number" otherwise display "Odd number".
#    Input: 11     Output: Odd Number
#    Input: 8      Output: Even Number

def ChkNum(no):
    if no % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which contains one function named as Add() which accepts two numbers
#    from user and returns addition of that two numbers.
#    Input: 11 5     Output: 16

def Add(no1, no2):
    return no1 + no2


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which displays 5 times Marvellous on screen.

def DisplayMarvellous():
    for i in range(5):
        print("Marvellous")


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which displays 10 to 1 on screen.
#    Output: 10 9 8 7 6 5 4 3 2 1

def DisplayReverse():
    for i in range(10, 0, -1):
        print(i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a program which accepts number from user and checks whether that number
#    is positive or negative or zero.

def CheckSign(no):
    if no > 0:
        print("Positive Number")
    elif no < 0:
        print("Negative Number")
    else:
        print("Zero")


#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Write a program which contains one function that accepts one number from user and
#    returns true if number is divisible by 5 otherwise returns false.
#    Input: 8     Output: False
#    Input: 25    Output: True

def DivisibleBy5(no):
    return no % 5 == 0


#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Write a program which accepts number from user and prints that number of "*" on screen.
#    Input: 5     Output: * * * * *

def PrintStars(no):
    for i in range(no):
        print("*", end=" ")
    print()


#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a program which displays first 10 even numbers on screen.
#    Output: 2 4 6 8 10 12 14 16 18 20

def FirstTenEven():
    for i in range(2, 21, 2):
        print(i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. Write a program which accepts name from user and displays length of its name.
#     Input: Marvellous     Output: 10

def NameLength(name):
    return len(name)


def main():
    Fun()

    ChkNum(int(input("Enter number : ")))

    print("Addition is :", Add(int(input("Enter first number : ")), int(input("Enter second number : "))))

    DisplayMarvellous()
    DisplayReverse()

    CheckSign(int(input("Enter number : ")))

    print(DivisibleBy5(int(input("Enter number : "))))

    PrintStars(int(input("Enter number : ")))
    FirstTenEven()

    print("Length of name is :", NameLength(input("Enter name : ")))


if __name__ == "__main__":
    main()
