n=int(input())
temp=n
revn=0
while temp>0:
    lastDigit=temp%10
    revn=revn*10+lastDigit
    temp//=10

print(revn)
print(n==revn)