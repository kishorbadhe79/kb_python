
# 7. Write a program which contains one function that accepts one number from user and
#    returns true if number is divisible by 5 otherwise returns false.
#    Input: 8      Output: False
#    Input: 25     Output: True

def DivisibleBy5(no):
    return no % 5 == 0


def main():
    no = int(input("Enter number : "))
    print(DivisibleBy5(no))


if __name__ == "__main__":
    main()
