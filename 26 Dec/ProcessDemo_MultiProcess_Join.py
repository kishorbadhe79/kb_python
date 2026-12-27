import time
import multiprocessing 


def SumEven(No):
    Sum = 0
    print("Sum even thread started")

    for i in range(2, No, 2):   # similar to if No % 2 == 0
        Sum = Sum + i
    
    print("Sum of Even element :", Sum) #2,4,6, ...


def SumOdd(No):
    Sum = 0

    print("Sum ODD thread started")

    for i in range(1, No, 2):   # similar to if No % 2 == 1
        Sum = Sum + i

    print("Sum of Odd element :", Sum) #1,3,5, ... 



def main():

    print("Main process thread started")

    start_time = time.perf_counter()

    p1 = multiprocessing.Process(target=SumEven, args=(900000,))
    p2 = multiprocessing.Process(target=SumOdd,  args=(900000,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end_time = time.perf_counter()

    print(f"Time required : {end_time - start_time:.4f}")
    print("Main Process Terminated")

if __name__ == "__main__":
    main()