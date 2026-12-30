
# 8. Write a program which accepts number from user and prints that number of "*" on screen.
#    Input: 5     Output: * * * * *

def PrintStars(no):
    for i in range(no):
        print("*", end=" ")
    print()


def main():
    no = int(input("Enter number : "))
    PrintStars(no)


if __name__ == "__main__":
    main()
