# 4. Write a program which accepts one number and prints cube of that number.
#    Input: 3     Output: 27

def Cube(no):
    return no * no * no


def main():
    value = int(input("Enter number to find cube : "))
    print("Cube is", Cube(value))


if __name__ == "__main__":
    main()
