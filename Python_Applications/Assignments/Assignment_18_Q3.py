
# 3. Write a program which accepts N numbers from user and stores it into List. Return Minimum number from that List.
#    Input Elements : 13 5 45 7
#    Output: 5



def MinCheck(data):
    CheckVar = data[0]
    for i in range(len(data)):
        if CheckVar > data[i]:
            CheckVar = data[i]
    return CheckVar


def main():
    totalNumbers = int(input("total number : "))
    UserInputs = []


    for i in range(totalNumbers):
        UserVal = int(input(f"Enter number for {i+1} : "))
        UserInputs.append(UserVal)

    result = MinCheck(UserInputs)
    print("Minimum is :", result)


if __name__ == '__main__':
    main()


