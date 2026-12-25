Data = list()  

Size = int(input("Enter total number of elements : "))

for i in range(Size):
    print(i+1, "number")
    no = int(input())
    Data.append(no)

print(Data)