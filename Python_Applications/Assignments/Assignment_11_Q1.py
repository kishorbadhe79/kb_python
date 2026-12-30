# 1. Write a program which accepts one number and checks whether it is prime or not.
#    Input: 11     Output: Prime Number

def CheckPrime(no):
    if no < 2:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False
    return True


def main():
    value = int(input("Enter number : "))

    if CheckPrime(value):
        print("Prime Number")
    else:
        print("Not a Prime Number")


if __name__ == "__main__":
    main()
