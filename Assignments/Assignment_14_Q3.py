# 3. Write a lambda function which accepts two numbers and returns maximum number.
maximum = lambda a, b : a if a > b else b


def main():
    print(maximum(10, 20))  # 20


if __name__ == "__main__":
    main()
