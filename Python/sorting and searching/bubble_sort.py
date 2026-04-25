arr=[64,27,58,16,38,49]

n=len(arr)

def bubblesort(arr):
    for i in range(0,n-1):
        swapped=False
        for j in range(0, n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1]=arr[j+1], arr[j]
                swapped=True
        if swapped==False:
            return arr
        
bubblesort(arr)
print(arr)

# TC: O(n^2)
# SC: O(1)