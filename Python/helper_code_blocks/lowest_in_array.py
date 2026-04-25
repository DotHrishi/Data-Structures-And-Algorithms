arr=[12,4,54,2,55,7,33,1]

currLow=arr[0]

for num in arr:
    if num<=currLow:
        currLow=num

print(currLow)