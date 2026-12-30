
# 5. Write a program which accepts one number from user and checks whether number is prime or not.
#    Input: 5     Output: It is Prime Number

def ChkPrime(no):
    if no < 2:
        return False
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True


def main():
    no = int(input("Enter number : "))

    if ChkPrime(no):
        print("It is Prime Number")
    else:
        print("It is not a Prime Number")


if __name__ == "__main__":
    main()
