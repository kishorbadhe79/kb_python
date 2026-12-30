age = int(input("Enter age for ticket price : "))
# if else ladder concept
#if(age >= 0 and age <= 10 ):
if((age >= 0) and (age <= 10)):
    print("free")
elif((age >= 11) and (age<=40)):
    print("1000 Rs")
elif((age >= 41) and (age <=65)):
    print("700 Rs")
else:
    print("500 Rs")