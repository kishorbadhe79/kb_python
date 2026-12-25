
CheckEven = lambda No: (No %2 == 0)

Increment = lambda No: No + 1



def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))       # ---->> Filter feature learning 

    print("Data after FILTERS : ", FData)

    MData = list(map(Increment, FData))          # ---->> Mapp feature learning 

    print("Data after MAP : ", MData)




if __name__ == "__main__":
    main()