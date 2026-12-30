
# 10. Write a program which accepts name from user and displays length of its name.
#     Input: Marvellous     Output: 10

def NameLength(name):
    return len(name)


def main():
    name = input("Enter name : ")
    print("Length of name is :", NameLength(name))


if __name__ == "__main__":
    main()
