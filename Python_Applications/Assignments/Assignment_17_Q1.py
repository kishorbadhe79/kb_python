
# 1. Create one module named as Arithmetic which contains 4 functions as Add(), Sub(),
#    Mult() and Div(). All functions accept two numbers and perform the operation.
#    Write one python program which calls all the functions from Arithmetic module
#    by accepting the parameters from user.

# Arithmetic.py  (kept in this file so it runs on its own; in a real module these
# four functions live in Arithmetic.py and the client uses "import Arithmetic")

def Add(no1, no2):
    return no1 + no2


def Sub(no1, no2):
    return no1 - no2


def Mult(no1, no2):
    return no1 * no2


def Div(no1, no2):
    return no1 / no2


def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    print("Addition is :", Add(no1, no2))
    print("Subtraction is :", Sub(no1, no2))
    print("Multiplication is :", Mult(no1, no2))
    print("Division is :", Div(no1, no2))


if __name__ == "__main__":
    main()
