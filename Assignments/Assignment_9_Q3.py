# 3. Write a program which accepts one number and prints square of that number.
#    Input: 5     Output: 25

def Square(no):
    return no * no


def main():
    value = int(input("Enter number to find square : "))
    print("Square is", Square(value))


if __name__ == "__main__":
    main()
