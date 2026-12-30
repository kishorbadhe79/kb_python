
# 5. Write a program which accepts N numbers from user and stores it into List. Return addition of all prime numbers from that List. 
#   Main python file accepts N numbers 
#   and passes each number to ChkPrime() function which is part of user defined module
#    named as MarvellousNum. Name of the function from main python file should be ListPrime().
#    Input Elements : 13 5 45 7 4 56 10 34 2 5 8


#    Output comming as 32 (13 + 5 + 7 + 2 + 5) ... not 54... may be i missed something :()


def ChkPrime(no):
    if no < 2:
        return False
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True


def ListPrime(data):
    total = 0
    for no in data:
        if ChkPrime(no):
            total += no
    return total


def main():
    size = int(input("Number of elements : "))
    data = []
    for i in range(size):
        data.append(int(input("Enter element : ")))

    print("Addition of primes is :", ListPrime(data))


if __name__ == "__main__":
    main()
