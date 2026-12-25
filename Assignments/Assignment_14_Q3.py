
# 3. Write a lambda function which accepts two numbers and returns maximum number.


# def maximum(a, b):
#    if a > b:
#        return a
#    else:
#        return b
 

maximum = lambda a, b : a if a > b else b  # reffered from external sites


def main():
    print(maximum(10, 20))  # 20


if __name__ == "__main__":
    main()
