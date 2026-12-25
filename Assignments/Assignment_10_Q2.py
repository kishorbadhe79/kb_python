# 2. Write a program which accepts one number and prints sum of first N natural numbers.
#    Input: 5     Output: 15

def SumNatural(no):
    total = 0
    for i in range(1, no + 1):
        total += i
    return total


def main():
    value = int(input("Enter number : "))
    print("Sum is", SumNatural(value))


if __name__ == "__main__":
    main()
