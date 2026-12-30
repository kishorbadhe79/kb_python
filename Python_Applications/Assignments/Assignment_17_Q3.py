
# 3. Write a program which accepts one number from user and returns its factorial.
#    Input: 5     Output: 120   
#    Factorial of a number is the product of all positive integers less than or equal to that number
#       Example: Factorial of 5 is 5 * 4 * 3 * 2 * 1 = 120 

def Factorial(no):
    result = 1
    for i in range(1, no + 1):
        result = result * i
        print("Intermediate result after multiplying by", i, "is", result)
    return result


def main():
    no = int(input("Enter number : "))
    print("Factorial is :", Factorial(no))

    # 3628800 asnwer for 10 as input 
    # 120 answer for 5 as input 


if __name__ == "__main__":
    main()
