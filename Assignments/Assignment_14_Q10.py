

# 10. Write a lambda function which accepts three numbers and returns largest number.

def largest(a, b, c):
    if a > b and a > c:
        return a
    elif b > c:
        return b
    else:
        return c


# largest = lambda a, b, c :        .... # not sure if this can be done correctly with a single expression 


def main():
    print(largest(11, 45, 30))  # 45


if __name__ == "__main__":
    main()
