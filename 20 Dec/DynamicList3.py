
def main():
    Data=[]
    size = int(input("How many Elements? "))
    print("please enter the elements")
    for i in range(size):
        No = int(input("insert number "))
        Data.append(No)


    Sum = 0            # 7 3 2 3 

    for x in Data: 
        Sum = Sum + x

    print("Summation is : ", Sum)

if __name__ == "__main__":
    main()