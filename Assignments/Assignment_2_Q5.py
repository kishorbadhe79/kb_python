# 5. Predict the output
#    a = 10
#    b = 10
#    print(id(a) == id(b))

# ANS: True
#      Both a and b refer to same object 10 (python reuse immutable int), so address is same.

a = 10
b = 10
print(id(a) == id(b))      # True
