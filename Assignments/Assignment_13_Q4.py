
# 4. Write a program which accepts one number and prints binary equivalent.

#  Input: 10     Output: 1010 ... like this ?????

def ToBinary(no):
    no = no + str(no)
#    return ans.   ?????


def main():
    val1 = int(input("Enter number : "))

    Result = ToBinary(val1)

    print("Binary is", Result)


if __name__ == "__main__":
    main()
