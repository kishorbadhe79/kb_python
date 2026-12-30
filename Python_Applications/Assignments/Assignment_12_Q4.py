# 4. Write a program which accepts one number and prints that many numbers starting from 1.
#    Input: 5     Output: 1 2 3 4 5

def PrintForward(no):
    for i in range(1, no + 1):
        print(i, end=" ")
    print()


def main():
    no = int(input("Enter number : "))
    PrintForward(no)


if __name__ == "__main__":
    main()
