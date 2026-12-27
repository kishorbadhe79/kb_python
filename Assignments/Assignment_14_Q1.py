
# 1. Write a lambda function which accepts one number and returns square of that number.

# def square(x):
#    return x * x

square = lambda x : x * x

def main():
    UserInput = int(input("Number"))

    print(square(UserInput))  # 25

# -------------------- Option 2
#    results = square(UserInput)
#    print(results)  # 25

# -------------------- Option 1
#   square(5)
#   print(square(5))  # 25


if __name__ == "__main__":
    main()
