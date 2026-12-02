def decreasing(n):
    if n==0:
        return
    else:
        print(n, end=" ")
        decreasing(n-1)
        increasing(n)
def increasing(n):
    if n==0:
        return
    else:
        increasing(n-1)
        print(n, end=" ")
number=int(input("Enter a number: "))
decreasing(number)