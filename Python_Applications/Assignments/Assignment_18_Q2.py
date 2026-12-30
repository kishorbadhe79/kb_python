
# 2. Write a program which accepts N numbers from user and stores it into List.
#    Return Maximum number from that List.


def main():
    totalNumbers = 0
    inputnumbers = []

    totalNumbers = int(input("Enter the number of elements: "))

    def MaxNum(data):
        ChkLargest = data[0]
        for no in data:
            if no > ChkLargest:
                ChkLargest = no
        return ChkLargest

    # print(list(range(totalNumbers)))

    for i in range(totalNumbers):


        inputval = int(input(f"Enter element {i+1} : "))        # tried to ask precise input sequence numbers 
        inputnumbers.append(inputval)

        #inputnumbers.append(int(input("Enter element : ")))


    result = MaxNum(inputnumbers)

    print("Maximum is :", result)


if __name__ == "__main__":
    main()




 