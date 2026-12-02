def sum_numbers(n,total=0):
    if n==0:
        print("\nBase case reached!")
        print("Returning final total:", total)
        return total
    else:
        print("\nCurrent value of n:", n)
        print("Previous total", total)
        total=total+n
        print("New total:", total)
        print("Calling function again...")
        return sum_numbers(n-1, total)
number= int(input("Enter the starting number:"))
result=sum_numbers(number)
print("\n=============")
print("FINAL ANSWER:", result)
print("===============")