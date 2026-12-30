
# 6. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: * * * * *
#            * * * *
#            * * *
#            * *
#            *

def ShrinkingStars(no):
    for row in range(no, 0, -1):
        for col in range(row):
            print("*", end=" ")
        print()


def main():
    no = int(input("Enter number : "))
    ShrinkingStars(no)


if __name__ == "__main__":
    main()
