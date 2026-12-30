# 5. Write a program which accepts one number and checks whether it is palindrome or not.
#    Input: 121     Output: Palindrome

def ReverseNumber(no):
    rev = 0
    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10
    return rev


def CheckPalindrome(no):
    return no == ReverseNumber(no)


def main():
    value = int(input("Enter number : "))

    if CheckPalindrome(value):
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()
