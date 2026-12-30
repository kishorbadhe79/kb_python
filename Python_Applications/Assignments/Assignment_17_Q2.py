
# 2. Write a program which accepts one number and displays below pattern.
#    Input: 5
#    Output: * * * * *
#            * * * * *
#            * * * * *
#            * * * * *
#            * * * * *

def SquareOfStars(no):
    for row in range(no):
        for col in range(no):
            print("*", end=" ")
        print()


def main():
    no = int(input("Enter number : "))
    SquareOfStars(no)


if __name__ == "__main__":
    main()
