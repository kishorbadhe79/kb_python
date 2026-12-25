#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which accepts one number and checks whether it is prime or not.
#    Input: 11     Output: Prime Number

def CheckPrime(no):
    if no < 2:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False
    return True


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts one number and prints count of digits in that number.
#    Input: 7521     Output: 4

def CountDigits(no):
    count = 0
    while no > 0:
        count += 1
        no = no // 10
    return count


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts one number and prints sum of digits.
#    Input: 123     Output: 6

def SumDigits(no):
    total = 0
    while no > 0:
        digit = no % 10
        total += digit
        no = no // 10
    return total


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts one number and prints reverse of that number.
#    Input: 123     Output: 321

def ReverseNumber(no):
    rev = 0
    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10
    return rev


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts one number and checks whether it is palindrome or not.
#    Input: 121     Output: Palindrome

def CheckPalindrome(no):
    return no == ReverseNumber(no)


def main():
    value = int(input("Enter number : "))

    if CheckPrime(value):
        print("Prime Number")
    else:
        print("Not a Prime Number")

    print("Count of digits :", CountDigits(value))
    print("Sum of digits :", SumDigits(value))
    print("Reverse number :", ReverseNumber(value))

    if CheckPalindrome(value):
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()
