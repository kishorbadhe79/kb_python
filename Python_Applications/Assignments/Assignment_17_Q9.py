
# 9. Write a program which accepts number from user and returns number of digits in that number.
#    Input: 5187934     Output: 7

def CountDigits(no):
    count = 0
    while no > 0:
        count += 1
        no = no // 10
    return count


def main():
    no = int(input("Enter number : "))
    print("Number of digits is :", CountDigits(no))


if __name__ == "__main__":
    main()
