m = 52
def bits(m):
    return bin(m)[2:]
print(bits(m))
print(bits(m).count('1'))
pos = 1
temp = m
while temp:
    if temp & 1:
        break
    pos+=1
    temp>>=1
print("The position of set bit is:",pos)
for i in range(1,7):
    result = "set" if m & (1 << (i - 1)) else "not set"
    print(f"Bit position {i} is {result}.")