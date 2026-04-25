arr=[36.84,56,18,93,24,48,76,12,57,29]

n=len(arr)

def insertionsort(arr):
    for i in range(1,n):
        insertIndex=i
        currVal=arr[i]
        for j in range(i-1,-1,-1):
            if arr[i]>currVal:
                arr[j+1]=arr[j]
                insertIndex=j
            else:
                break
        arr[insertIndex]=currVal
    
insertionsort(arr)
print(arr)

# TC: O(n^2)
# SC: O(1)
