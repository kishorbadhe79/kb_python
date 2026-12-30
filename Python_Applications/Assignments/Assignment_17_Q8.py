
# 8. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: 1
#            1 2
#            1 2 3
#            1 2 3 4
#            1 2 3 4 5

def GrowingNumbers(no):
    for row in range(1, no + 1):
        for col in range(1, row + 1):
            print(col, end=" ")
        print()


def main():
    no = int(input("Enter number : "))
    GrowingNumbers(no)


if __name__ == "__main__":
    main()
