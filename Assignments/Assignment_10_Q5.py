# 5. Write a program which accepts one number and prints all odd numbers till that number.
#    Input: 10     Output: 1 3 5 7 9

def PrintOdd(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")
    print()


def main():
    value = int(input("Enter number : "))
    PrintOdd(value)


if __name__ == "__main__":
    main()
