# 2. Write a program which accepts one number and prints count of digits in that number.
#    Input: 7521     Output: 4

def CountDigits(no):
    count = 0
    while no > 0:
        count += 1
        no = no // 10
    return count


def main():
    value = int(input("Enter number : "))
    print("Count of digits :", CountDigits(value))


if __name__ == "__main__":
    main()
