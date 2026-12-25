
from functools import reduce

CheckEven = lambda No : (No %2 == 0)

Increment = lambda No : No + 1

Addtion = lambda A,B : A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))       # ---->> FILTERS feature Applied -  learning 

    print("Data after FILTERS : ", FData)

    MData = list(map(Increment, FData))          # ---->> MAPP feature Applied -  learning 

    print("Data after MAP : ", MData)
                               #3,5,7 

    RData = reduce(Addtion, MData)          # ---->> REDUCE feature Applied -  learning 
            # 3+5+7 = 15
    print("Data after REDUCE : ", RData)



if __name__ == "__main__":
    main()