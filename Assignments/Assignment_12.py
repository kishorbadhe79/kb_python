#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which accepts one character and checks whether it is vowel or consonant.
#    Input: a     Output: Vowel

def CheckVowel(ch):
    if ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts one number and prints its factors.
#    Input: 12     Output: 1 2 3 4 6 12

def PrintFactors(no):
    for i in range(1, no + 1):
        if no % i == 0:
            print(i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Calculate(value1, value2):
    add = value1 + value2
    sub = value1 - value2
    mul = value1 * value2

    print("Addition is", add)
    print("Substraction is", sub)
    print("Multiplication is", mul)

    if value2 != 0:
        print("Division is", value1 / value2)
    else:
        print("Division is not possible")


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number and prints that many numbers starting from 1.
#    Input: 5     Output: 1 2 3 4 5

def PrintForward(no):
    for i in range(1, no + 1):
        print(i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts one number and prints that many numbers in reverse order.
#    Input: 5     Output: 5 4 3 2 1

def PrintReverse(no):
    for i in range(no, 0, -1):
        print(i, end=" ")
    print()


def main():
    ch = input("Enter one character : ")
    CheckVowel(ch)

    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    Calculate(value1, value2)

    no = int(input("Enter number : "))
    PrintFactors(no)
    PrintForward(no)
    PrintReverse(no)


if __name__ == "__main__":
    main()
