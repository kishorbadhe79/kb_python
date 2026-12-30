import time

import os

def SumCube(no):
    Sum = 0
    print("PID is :", os.getpid())
    for i in range(1, no+1):
        Sum = Sum + (i**3)

    return Sum


print(SumCube(5))


def main():
    start_time = time.perf_counter()

    Data = [1000000,2000000,3000000,4000000]

    Result = []

    for no in Data:
        Ret = SumCube(no)
        Result.append(Ret)

    print(Result)

    end_time = time.perf_counter()
    print(f"time required {end_time - start_time:.4f}")


if __name__ == "__main__":
    main()