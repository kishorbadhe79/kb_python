from functools import reduce

# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
product = lambda nums : reduce(lambda x, y : x * y, nums)


def main():
    print("Product :", product([1, 2, 3, 4, 5]))


if __name__ == "__main__":
    main()
