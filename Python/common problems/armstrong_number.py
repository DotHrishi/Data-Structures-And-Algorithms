n=int(input())
temp=n
total=0
k=len(str(n)) #O(n)

while temp>0: #O(n)
    dig=temp%10
    total+=dig**k
    temp//=10

print(total==n)

#SC: O(1)