#---------------------- QUESTION & ANSWER 1 -----------------------------#

# 1. Write a program to display Value, Type, Memory address for a variable using appropriate built-in functions.

kb = 42
print("Value:", kb)
print("Type:", type(kb))
print("Memory address:", id(kb))


#---------------------- QUESTION & ANSWER 2 -----------------------------#

# 2. What is the difference between  a = 10, b = 10  and  a = [10], b = [10]. Explain using id().

# ANS: a = 10 and b = 10 -> int is immutable, so python reuse same object. Both a and b point to same address.
#      a = [10] and b = [10] -> list is mutable, so python make two separate lists. Both have different address.

a = 10
b = 10
print(id(a), id(b))        # same

a = [10]
b = [10]
print(id(a), id(b))        # different


#---------------------- QUESTION & ANSWER 3 -----------------------------#

# 3. What does the id() function return? Is the value returned by id() same for two variables holding the same value?

# ANS: id() returns the memory address (unique identity) of the object.
#      Not always. For small int / same string (immutable) its same, but for list its different even if value is same.


#---------------------- QUESTION & ANSWER 4 -----------------------------#

# 4. What is the purpose of getsizeof()? Why is memory size different for different data types?

# ANS: getsizeof() tells how many bytes an object takes in memory.
#      Size is different because each data type store different things. int is small, str and list take more as they hold more data.

from sys import getsizeof

x = 10
y = 3.14
lst = [1, 2, 3]
print(getsizeof(x))        # 28
print(getsizeof(y))        # 24
print(getsizeof(lst))      # 88  (may vary by system)


#---------------------- QUESTION & ANSWER 5 -----------------------------#

# 5. Predict the output
#    a = 10
#    b = 10
#    print(id(a) == id(b))

# ANS: True
#      Both a and b refer to same object 10 (python reuse immutable int), so address is same.

a = 10
b = 10
print(id(a) == id(b))      # True


#---------------------- QUESTION & ANSWER 6 -----------------------------#

# 6. Write a program that accepts two numbers from user and prints their Addition, Subtraction, Multiplication, Division

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    add = value1 + value2
    sub = value1 - value2
    mul = value1 * value2

    print("Addition is", add)
    print("Substraction is", sub)
    print("Multiplication is", mul)

    if value2 != 0:
        print("Division is", value1 / value2)
    else:
        print("Division is not possible")

main()


#---------------------- QUESTION & ANSWER 7 -----------------------------#

# 7. Why does the input() function always return a string? How can you convert it to another data type?

# ANS: input() reads whatever user type on keyboard as text, so it gives str always.
#      To convert use int(), float() etc.  like  no = int(input("Enter number : "))


#---------------------- QUESTION & ANSWER 8 -----------------------------#

# 8. Predict the output
#    x = input("Enter number: ")
#    print(type(x))

# ANS: <class 'str'>
#      Because input() always return string, even if we enter number like 10.

x = input("Enter number: ")
print(type(x))


#---------------------- QUESTION & ANSWER 9 -----------------------------#

# 9. Write a program to take user's name and age and display: Hello <name>, you will turn <age+1> next year.

name = input("Enter name : ")
age = int(input("Enter age : "))
print("Hello", name + ", you will turn", age + 1, "next year.")


#---------------------- QUESTION & ANSWER 10 -----------------------------#

# 10. What will be the output: print("10" + "20")  and  print(10 + 20). Explain the difference.

# ANS: 
# "10" + "20" -> 1020  (strings, so + joins them)
#  10 + 20    -> 30    (numbers, so + adds them)

print("10" + "20")        # 1020
print(10 + 20)           # 30
