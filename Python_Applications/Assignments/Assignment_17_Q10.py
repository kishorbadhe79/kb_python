
# 10. Write a program which accepts number from user and returns addition of digits in that number.
#     Input: 5187934     Output: 37

def SumDigits(no):
    total = 0
    while no > 0:
        total += no % 10
        no = no // 10
    return total


def main():
    no = int(input("Enter number : "))
    print("Addition of digits is :", SumDigits(no))


if __name__ == "__main__":
    main()
