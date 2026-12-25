# 10. Write a lambda function which accepts three numbers and returns largest number.
largest = lambda a, b, c : a if a > b and a > c else (b if b > c else c)


def main():
    print(largest(11, 45, 30))  # 45


if __name__ == "__main__":
    main()
