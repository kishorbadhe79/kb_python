from functools import reduce

# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
maximum = lambda nums : reduce(lambda x, y : x if x > y else y, nums)


def main():
    print("Maximum :", maximum([1, 25, 3, 10, 5]))


if __name__ == "__main__":
    main()
