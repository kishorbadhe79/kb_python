

# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.


squares = lambda nums : map(lambda x : x * x, nums)

# def square(*numbers):
#    return list(map(lambda x : x * x, numbers))

squares = lambda nums : list(map(lambda x : x * x, nums))


def main():
    print("Squares :", squares([1, 2, 3, 4, 5]))


if __name__ == "__main__":
    main()
