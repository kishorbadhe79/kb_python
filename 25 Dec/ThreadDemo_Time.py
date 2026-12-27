import time  # Sivos Battery 

def SumEven(No):
    Sum = 0

    for i in range(2, No, 2):   # similar to if No % 2 == 0
        Sum = Sum + i
    
    print("Sum of Even element :", Sum) #2,4,6, ...

def SumOdd(No):
    Sum = 0

    for i in range(1, No, 2):   # similar to if No % 2 == 1
        Sum = Sum + i

    print("Sum of Odd element :", Sum) #1,3,5, ... 

def main():
    start_time = time.perf_counter()
    SumEven(1000)
    SumOdd(1000)
    end_time = time.perf_counter()

    print(f"Time required : {end_time - start_time:.4f}")

if __name__ == "__main__":
    main()