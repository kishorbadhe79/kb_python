# 6. Write a program that accepts two numbers from user and prints their Addition, Subtraction, Multiplication, Division

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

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


main()
