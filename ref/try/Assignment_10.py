#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which accepts one number and prints multiplication table of that number.
#    Input: 4     Output: 4 8 12 16 20 24 28 32 36 40

def Table(no):
    for i in range(1, 11):
        print(no * i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts one number and prints sum of first N natural numbers.
#    Input: 5     Output: 15

def SumNatural(no):
    total = 0
    for i in range(1, no + 1):
        total += i
    return total


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts one number and prints factorial of that number.
#    Input: 5     Output: 120

def Factorial(no):
    ans = 1
    for i in range(1, no + 1):
        ans = ans * i
    return ans


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number and prints all even numbers till that number.
#    Input: 10     Output: 2 4 6 8 10

def PrintEven(no):
    for i in range(2, no + 1, 2):
        print(i, end=" ")
    print()


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts one number and prints all odd numbers till that number.
#    Input: 10     Output: 1 3 5 7 9

def PrintOdd(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")
    print()


def main():
    value = int(input("Enter number : "))

    Table(value)
    print("Sum is", SumNatural(value))
    print("Factorial is", Factorial(value))
    PrintEven(value)
    PrintOdd(value)


if __name__ == "__main__":
    main()
