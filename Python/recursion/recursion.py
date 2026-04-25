#head recursion where print job is done before calling function
#TC: O(n)
#SC: O(n) due to function call stack
count=0
def greet():
    global count
    if count==5:
        return
    print("Hello")
    count+=1
    greet()

greet()

#tail recursion where print job is done after calling function
#TC: O(n)
#SC: O(n) due to function call stack
count=0
def greet():
    global count
    if count==5:
        return
    count+=1
    greet()
    print("Hello")

greet()