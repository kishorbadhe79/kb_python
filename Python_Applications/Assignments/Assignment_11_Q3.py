# 3. Write a program which accepts one number and prints sum of digits.
#    Input: 123     Output: 6

def SumDigits(no):
    total = 0
    while no > 0:
        digit = no % 10
        total += digit
        no = no // 10
    return total


def main():
    value = int(input("Enter number : "))
    print("Sum of digits :", SumDigits(value))


if __name__ == "__main__":
    main()
