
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


def main():
    size = int(input("Number of elements : "))
    data = []
    for i in range(size):
        data.append(int(input("Enter element : ")))

    print("Minimum is :", ListMin(data))


if __name__ == "__main__":
    main()
