nums=[23,54,1,6,8,3,21,89,4,3,9,0,2,7,1]

left, right=min(nums),max(nums)
target=int(input("Enter number to search: "))

while left<=right:
    mid=(left+right)//2
    if mid==target:
        print(f"Found {target} in the list at index {nums.index(mid)}.")
        break
    elif mid<target:
        left=mid+1
    else:
        right=mid-1