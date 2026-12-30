
# 3. Write a program which accepts one number from user and returns its factorial.
#    Input: 5     Output: 120

def Factorial(no):
    result = 1
    for i in range(1, no + 1):
        result = result * i
    return result


def main():
    no = int(input("Enter number : "))
    print("Factorial is :", Factorial(no))


if __name__ == "__main__":
    main()
