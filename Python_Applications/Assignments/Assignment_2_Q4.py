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
