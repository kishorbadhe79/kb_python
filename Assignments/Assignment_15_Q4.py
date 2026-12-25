from functools import reduce

# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
Sum = lambda nums : reduce(lambda x, y : x + y, nums)


def main():
    print("Addition :", Sum([1, 2, 3, 4, 5]))


if __name__ == "__main__":
    main()
