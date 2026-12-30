
# 4. Write a program which accepts N numbers from user and stores it into List.
#    Accept one another number from user and return frequency of that number from List.
#    Input Elements : 13 5 45 7 4 56 5 34 2 5 65
#    Element to search : 5
#    Output: 3


def searchVal(newVal, UserListInput):
    count = 0
    for i in range(len(UserListInput)):
        if UserListInput[i] == newVal:
            count += 1
    return count
 
def main():
    totalNum = int(input("Number of elements : ")) 
    UserListInput = [] 

    for i in range(totalNum):
        userVal = int(input(f"Enter number for {i+1}"))
        UserListInput.append(userVal)


    newVal = int(input("Element to search : "))

    result = searchVal(newVal,UserListInput)
    print("Frequency is :", result)









if __name__ == "__main__":
    main()




"""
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
"""