arr=[1,2,3,4,5]

left=arr[1]
right=arr[-2]
def rev(arr, left, right):
    if left>=right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    rev(arr, left+1, right-1)

print("Before reversing:", arr)
rev(arr, left, right)
print("After reversing:", arr)