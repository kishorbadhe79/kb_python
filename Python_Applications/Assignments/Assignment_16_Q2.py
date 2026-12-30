
# 2. Write a program which contains one function named as ChkNum() which accepts one number.
#    If number is even then display "Even number" otherwise display "Odd number".
#    Input: 11     Output: Odd Number
#    Input: 8      Output: Even Number

def ChkNum(no):
    if no % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


def main():
    no = int(input("Enter number : "))
    ChkNum(no)


if __name__ == "__main__":
    main()
