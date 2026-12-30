
# 7. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: 1 2 3 4 5
#            1 2 3 4 5
#            1 2 3 4 5
#            1 2 3 4 5
#            1 2 3 4 5

def RepeatedNumbers(no):
    for row in range(no):
        for col in range(1, no + 1):
            print(col, end=" ")
        print()


def main():
    no = int(input("Enter number : "))
    RepeatedNumbers(no)


if __name__ == "__main__":
    main()
