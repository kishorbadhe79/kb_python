# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
div_3_5 = lambda nums : list(filter(lambda x : x % 3 == 0 and x % 5 == 0, nums))


def main():
    print("Divisible by 3 and 5 :", div_3_5([1, 3, 5, 15, 30, 45, 50]))


if __name__ == "__main__":
    main()
