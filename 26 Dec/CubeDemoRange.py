
# CPU - Centeral Process unit # Chk Programiz
# ALU - Arthmetic - Math co processor

def SumCube(no):
    Sum = 0

    for i in range(1, no+1):
        Sum = Sum + (i**3)

    return Sum


print(SumCube(5))