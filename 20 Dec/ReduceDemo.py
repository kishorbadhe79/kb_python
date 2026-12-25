from functools import reduce

def CheckEven(No):
    return (No %2 == 0)

def Increment(No):
    return No + 1

def Addtion(A,B):
    return A+B 


def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))       # ---->> FILTERS feature Applied -  learning 

    print("Data after FILTERS : ", FData)

    MData = list(map(Increment, FData))          # ---->> MAPP feature Applied -  learning 

    print("Data after MAP : ", MData)


    RData = reduce(Addtion, MData)          # ---->> REDUCE feature Applied -  learning 

    print("Data after REDUCE : ", RData)



if __name__ == "__main__":
    main()