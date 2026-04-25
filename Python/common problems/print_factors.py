#TC :O(n)
#SC :O(k) k is number of factors

# result=[]
# n=32
# for i in range(1,n//2+1):
#     if n%i==0:
#         result.append(i)

# result.append(n)
# print(result)

#TC :O(root n)
#SC :O(k) k is number of factors

result=[]
n=32
i=1
while i*i<=n:
    if n%i==0:
        result.append(i)
        if i!=n//i:
            result.append(n//i)
    i+=1
    
result.sort() #O(nlogn)
print(result)