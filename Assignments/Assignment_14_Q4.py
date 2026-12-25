# 4. Write a lambda function which accepts two numbers and returns minimum number.
minimum = lambda a, b : a if a < b else b


def main():
    print(minimum(10, 20))  # 10


if __name__ == "__main__":
    main()
