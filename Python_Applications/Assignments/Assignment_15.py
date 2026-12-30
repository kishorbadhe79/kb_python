from functools import reduce

#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
squares = lambda nums : list(map(lambda x : x * x, nums))

#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.
even_nums = lambda nums : list(filter(lambda x : x % 2 == 0, nums))

#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.
odd_nums = lambda nums : list(filter(lambda x : x % 2 != 0, nums))

#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
Sum = lambda nums : reduce(lambda x, y : x + y, nums)

#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
maximum = lambda nums : reduce(lambda x, y : x if x > y else y, nums)

#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.
minimum = lambda nums : reduce(lambda x, y : x if x < y else y, nums)

#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
long_names = lambda names : list(filter(lambda name : len(name) > 5, names))

#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
div_3_5 = lambda nums : list(filter(lambda x : x % 3 == 0 and x % 5 == 0, nums))

#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
product = lambda nums : reduce(lambda x, y : x * y, nums)

#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
count_even = lambda nums : len(list(filter(lambda x : x % 2 == 0, nums)))


def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 30, 45]
    print("Input data :", Data)

    print("Squares :", squares(Data))
    print("Even numbers :", even_nums(Data))
    print("Odd numbers :", odd_nums(Data))
    print("Addition :", Sum(Data))
    print("Maximum :", maximum(Data))
    print("Minimum :", minimum(Data))
    print("Long names :", long_names(["Python", "Java", "Marvellous", "Pune"]))
    print("Divisible by 3 and 5 :", div_3_5(Data))
    print("Product :", product([1, 2, 3, 4, 5]))
    print("Count of even :", count_even(Data))


if __name__ == "__main__":
    main()
