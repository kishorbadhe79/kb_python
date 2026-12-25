# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Calculate(value1, value2):
    add = value1 + value2
    sub = value1 - value2
    mul = value1 * value2

    print("Addition is", add)
    print("Substraction is", sub)
    print("Multiplication is", mul)

    if value2 != 0:
        print("Division is", value1 / value2)
    else:
        print("Division is not possible")


def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))
    Calculate(value1, value2)


if __name__ == "__main__":
    main()
