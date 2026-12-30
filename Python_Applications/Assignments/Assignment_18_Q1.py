
# 1. Write a program which accepts N numbers from user and stores it into List. Return addition of all elements from that List.

#    Input: Number of element: 6

#   Input Elements : 13 5 45 7 4 56
#    Output shows 130 on terminal 

#   if Input Elements : 11 21 51 101 108 13
#    Output is 315 on terminal


from unittest import result


def DataListAddition(dataList):
    total = 0
    for i in dataList:
        total = total + i
    return total


def main():
    totalnum = int(input("total Numbers you want to add:"))
    storeData = []

    for i in range(totalnum):
        UserVal = int(input("Enter element : "))
        storeData.append(UserVal)

    result = DataListAddition(storeData)
    print("Addition is :", result)


if __name__ == "__main__":
    main()
