n=int(input())
temp=n

for i in range(2,temp+1):
    while temp%i==0:
        print(i, end=" ")
        temp//=i
        if temp==1:
            break

#TC :O(n)
#SC :O(1)