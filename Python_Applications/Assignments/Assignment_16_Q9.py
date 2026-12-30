
# 9. Write a program which displays first 10 even numbers on screen.
#    Output: 2 4 6 8 10 12 14 16 18 20

def FirstTenEven():
    for i in range(2, 21, 2):
        print(i, end=" ")
    print()


def main():
    FirstTenEven()


if __name__ == "__main__":
    main()
