
# 3. Write a program which accepts one number and checks whether it is perfect number or not.

#    Input:6     Output: Perfect Number ...... > this is reffered as this one is bit confusing for me due to Perfect Number calculations.


def CheckPerfect(no):
    total = 0
    for i in range(1, no):
        if no % i == 0:
            total += i
    return total == no


def main():
    no = int(input("Enter number : "))

    if CheckPerfect(no):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


if __name__ == "__main__":
    main()
