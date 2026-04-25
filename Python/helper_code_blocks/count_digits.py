#O(1), SC: O(1)
from math import *

n=int(input())

if n==0:
    print(1)
else:
    print(int(log10(n))+1)

#O(n), SC: O(1)
x=n
count=0

while x>0:
    count+=1
    x//=10

print(count)

#if n//2 then log2(n) if n//5 then log5(n)
