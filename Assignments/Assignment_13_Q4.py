# 4. Write a program which accepts one number and prints binary equivalent.
#    Input: 10     Output: 1010

def ToBinary(no):
    ans = ""
    while no > 0:
        ans = str(no % 2) + ans
        no = no // 2
    return ans


def main():
    no = int(input("Enter number : "))
    print("Binary is", ToBinary(no))


if __name__ == "__main__":
    main()
