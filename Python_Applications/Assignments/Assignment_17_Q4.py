
# 4. Write a program which accepts one number from user and returns addition of its factors.
#    Input: 12     Output: 16  (1+2+3+4+6)

def SumFactors(no):
    total = 0
    for i in range(1, no // 2 + 1):
        if no % i == 0:
            total += i
    return total


def main():
    no = int(input("Enter number : "))
    print("Addition of factors is :", SumFactors(no))


if __name__ == "__main__":
    main()
