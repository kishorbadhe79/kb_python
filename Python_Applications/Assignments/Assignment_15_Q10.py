# 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
count_even = lambda nums : len(list(filter(lambda x : x % 2 == 0, nums)))


def main():
    print("Count of even :", count_even([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))


if __name__ == "__main__":
    main()
