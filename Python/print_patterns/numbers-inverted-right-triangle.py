def nNumberTriangle(n: int) -> None:
    # Write your solution here.
    for i in range(n,-1,-1):
        for j in range(1,i+1):
            print(f'{j} ',end='')
        print()
    pass

n = int(input("Enter the size of the inverted right triangle (n): "))
nNumberTriangle(n)