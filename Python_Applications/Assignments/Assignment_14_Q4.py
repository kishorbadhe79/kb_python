
# 4. Write a lambda function which accepts two numbers and returns minimum number.

#def minimum(a, b):
#    if a < b:
#        return a
#    else:
#        return b

minimum = lambda a, b : a if a < b else b  # reffered from external sites

def main():
    print(minimum(10, 20))  # 10


if __name__ == "__main__":
    main()
