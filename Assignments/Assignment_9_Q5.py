# 5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
#    Input: 15     Output: Divisible by 3 and 5

def CheckDivisible(no):
    if no % 3 == 0 and no % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")


def main():
    value = int(input("Enter number to check divisibility : "))
    CheckDivisible(value)


if __name__ == "__main__":
    main()
