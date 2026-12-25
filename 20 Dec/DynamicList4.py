
def Summation(Values):
     Sum = 0            # 7 3 2 3 

     for x in Values: 
         Sum = Sum + x
         
     print(Sum)

    
def main():
    Data=[]
    size = int(input("How many Elements? "))
    print("please enter the elements")
    for i in range(size):
        No = int(input("insert number "))
        Data.append(No)
    
    Summation(Data)


if __name__ == "__main__":
    main()