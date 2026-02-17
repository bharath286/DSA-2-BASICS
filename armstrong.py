#code to print armstrong/navscisstic number
n=int(input("enter a number:"))
s=0
copy=n
while n!=0:
    r=n%10
    s=s+r**3
    n=n//10
print("sum:",s)
if copy==s:
    print(copy, "armstrong number:")
else:
    print(copy," is not a armstrong number")
