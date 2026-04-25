arr=[12,43,22,7,3,7,44,3]

n=len(arr)

def selectionsort(arr):
    for i in range(0,n-1):
        lowest=i
        for j in range(i+1,n):
            if arr[j]<arr[lowest]:
                lowest=j
        arr[i], arr[lowest]=arr[lowest], arr[i]
        
selectionsort(arr)
print(arr)

# TC: O(n^2)
# SC: O(1)
