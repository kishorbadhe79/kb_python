CheckEven = lambda No : (No %2 == 0)        # ---->> by using LAMBADA 

def main():
    Data = [1,2,3,4,5,6]
    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))       # ---->> Filter feature learning 
    
    print("Data after filter : ", FData)


if __name__ == "__main__":
    main()