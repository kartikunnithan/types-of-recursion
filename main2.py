def countdown(n):
    if n==0:
        print("Recursion stopped!")
    else:
        print(n)
        return countdown(n-1)
number=int(input("Enter a number: "))
countdown(number)