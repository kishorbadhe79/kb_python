# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
#    Input: 11 21     Output: 21 is greater

def ChkGreater(no1, no2):
    if no1 > no2:
        print(no1, "is greater")
    else:
        print(no2, "is greater")


def main():
    value1 = int(input("Enter first number to check greater : "))
    value2 = int(input("Enter second number to check greater : "))
    ChkGreater(value1, value2)


if __name__ == "__main__":
    main()
