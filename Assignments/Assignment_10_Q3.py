# 3. Write a program which accepts one number and prints factorial of that number.
#    Input: 5     Output: 120

def Factorial(no):
    ans = 1
    for i in range(1, no + 1):
        ans = ans * i
    return ans


def main():
    value = int(input("Enter number : "))
    print("Factorial is", Factorial(value))


if __name__ == "__main__":
    main()
