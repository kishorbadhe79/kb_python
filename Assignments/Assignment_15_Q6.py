from functools import reduce

# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.
minimum = lambda nums : reduce(lambda x, y : x if x < y else y, nums)


def main():
    print("Minimum :", minimum([10, 25, 3, 18, 5]))


if __name__ == "__main__":
    main()
