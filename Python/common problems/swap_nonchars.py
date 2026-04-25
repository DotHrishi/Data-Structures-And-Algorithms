string="ab2&92c!83m^wr*efwuh"
string=list(string)

left, right=0,len(string)-1

def ischar(x):
    if x.isalnum():
        return True
    return False

while left<=right:
    if ischar(string[left])==True and ischar(string[right])==True:
        string[left],string[right]=string[right],string[left]
        left+=1
        right-=1
    elif ischar(string[left])==True:
        right-=1
    else:
        left+=1

print(''.join(i for i in string))
