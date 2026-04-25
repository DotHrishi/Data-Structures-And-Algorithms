def nForest(n:int) ->None:
    # Write your solution here.
    for i in range(n):
        for j in range(i+1):
            print('* ',end="")
        print()
    pass

n = int(input("Enter the size of the forest (n): "))
nForest(n)