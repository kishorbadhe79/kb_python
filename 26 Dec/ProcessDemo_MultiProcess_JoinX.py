import multiprocessing 
from operator import ge
import os

def SumEven():
    print("SumEven** function - PROCESS started", os.getpid())
    print("PID of PARENT ID of SumEven** Funciton is : ", os.getppid())


def SumOdd():
    print("SumOdd** function - PROCESS started", os.getpid())
    print("PID of PARENT ID of SumOdd** Funciton is : ", os.getppid())


def main():
    print("Main process started with P-ID :", os.getpid())

    print("PID of parent process of MAIN PROCESS PPID is : ", os.getppid())

    p1 = multiprocessing.Process(target=SumEven)
    p2 = multiprocessing.Process(target=SumOdd)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Main Process Terminated")

if __name__ == "__main__":
    main()