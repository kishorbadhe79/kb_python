def SumEven(No):
    Sum = 0

    for i in range(2, No, 2):   # similar to if No % 2 == 0
        Sum = Sum + i
    
    print("Sum of Even element :", Sum)


def SumOdd(No):
    Sum = 0

    for i in range(1, No, 2):   # similar to if No % 2 == 1
        Sum = Sum + i

    print("Sum of Odd element :", Sum)
    

def main():
    SumEven(100000000)
    SumOdd(100000000)


if __name__ == "__main__":
    main()