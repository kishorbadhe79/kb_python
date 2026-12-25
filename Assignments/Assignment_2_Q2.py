# 2. What is the difference between  a = 10, b = 10  and  a = [10], b = [10]. Explain using id().

# ANS: a = 10 and b = 10 -> int is immutable, so python reuse same object. Both a and b point to same address.
#      a = [10] and b = [10] -> list is mutable, so python make two separate lists. Both have different address.

a = 10
b = 10
print(id(a), id(b))        # same

a = [10]
b = [10]
print(id(a), id(b))        # different
