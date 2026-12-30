Data = (10,20,30,40)

print("before", Data)

# Data[0] = 11    ---->>  ERROR due to Tuple is unMutable - wont change Tuple
# Data[1] = 21    ---->>  ERROR due to Tuple is unMutable - wont add or modify Tuple
# Data.append(50) ---->>  ERROR due to Tuple is unMutable - wont change Tuple


print("After ", Data)
