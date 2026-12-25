# 1. Write a program which accepts one number and prints multiplication table of that number.
#    Input: 4     Output: 4 8 12 16 20 24 28 32 36 40

def Table(no):
    for i in range(1, 11):
        print(no * i, end=" ")
    print()


def main():
    value = int(input("Enter number : "))
    Table(value)


if __name__ == "__main__":
    main()
