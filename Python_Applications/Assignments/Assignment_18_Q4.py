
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


def main():
    size = int(input("Number of elements : "))
    data = []
    for i in range(size):
        data.append(int(input("Enter element : ")))

    search = int(input("Element to search : "))
    print("Frequency is :", Frequency(data, search))


if __name__ == "__main__":
    main()
