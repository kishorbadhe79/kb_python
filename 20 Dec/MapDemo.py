
def CheckEven(No):
    return (No %2 == 0)

def Increment(No):
    return No + 1



def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))       # ---->> Filter feature learning 

    print("Data after FILTERS : ", FData)

    MData = list(map(Increment, FData))          # ---->> Mapp feature learning 

    print("Data after MAP : ", MData)


 #   RData = list(map(Increment, MData))          # ---->> Mapp feature learning 

 #   print("Data after REDUCE : ", RData)



if __name__ == "__main__":
    main()