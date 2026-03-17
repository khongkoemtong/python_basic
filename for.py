import math

N = int(input("Enter N : "))

sum = 0

for i in range(1,N+1):
    sum += math.cos(i)


print(sum)    