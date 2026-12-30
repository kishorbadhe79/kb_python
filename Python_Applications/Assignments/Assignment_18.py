#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program which accepts N numbers from user and stores it into List.
#    Return addition of all elements from that List.
#    Input: Number of elements : 6
#    Input Elements : 13 5 45 7 4 56
#    Output: 130

def ListSum(data):
    total = 0
    for no in data:
        total += no
    return total


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a program which accepts N numbers from user and stores it into List.
#    Return Maximum number from that List.
#    Input Elements : 13 5 45 7 4 56 34
#    Output: 56

def ListMax(data):
    largest = data[0]
    for no in data:
        if no > largest:
            largest = no
    return largest


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a program which accepts N numbers from user and stores it into List.
#    Return Minimum number from that List.
#    Input Elements : 13 5 45 7
#    Output: 5

def ListMin(data):
    smallest = data[0]
    for no in data:
        if no < smallest:
            smallest = no
    return smallest


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a program which accepts N numbers from user and stores it into List.
#    Accept one another number from user and return frequency of that number from List.
#    Input Elements : 13 5 45 7 4 56 5 34 2 5 65
#    Element to search : 5
#    Output: 3

def Frequency(data, search):
    count = 0
    for no in data:
        if no == search:
            count += 1
    return count


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a program which accepts N numbers from user and stores it into List.
#    Return addition of all prime numbers from that List. Main python file accepts N numbers
#    and passes each number to ChkPrime() function which is part of user defined module
#    named as MarvellousNum. Name of the function from main python file should be ListPrime().
#    Input Elements : 13 5 45 7 4 56 10 34 2 5 8
#    Output: 32 (13 + 5 + 7 + 2 + 5)
#    Note: the question sheet shows 54, but the primes add up to 32.

# MarvellousNum.py
def ChkPrime(no):
    if no < 2:
        return False
    for i in range(2, int(no ** 0.5) + 1):
        if no % i == 0:
            return False
    return True

# Main file (same folder as MarvellousNum.py):
#     from MarvellousNum import ChkPrime

def ListPrime(data):
    total = 0
    for no in data:
        if ChkPrime(no):
            total += no
    return total


def ReadList():
    size = int(input("Number of elements : "))
    data = []
    for i in range(size):
        data.append(int(input("Enter element : ")))
    return data


def main():
    data = ReadList()

    print("Addition is :", ListSum(data))
    print("Maximum is :", ListMax(data))
    print("Minimum is :", ListMin(data))

    search = int(input("Element to search : "))
    print("Frequency is :", Frequency(data, search))

    print("Addition of primes is :", ListPrime(data))


if __name__ == "__main__":
    main()
