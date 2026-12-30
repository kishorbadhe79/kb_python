
# 2. Write a program which accepts N numbers from user and stores it into List.
#    Return Maximum number from that List.


def ListMax(data):
    largest = data[0]
    for no in data:
        if no > largest:
            largest = no
    return largest


def main():
    size = int(input("Number of elements : "))
    data = []
    for i in range(size):
        data.append(int(input("Enter element : ")))

    print("Maximum is :", ListMax(data))


if __name__ == "__main__":
    main()
