#code to check strong number
n=int(input("enter a number:"))
copy=n
s=0
while n!=0:
    n1=n%10
    f=1
    i=1
    while i<=n1:
        f=f*i
        i=i+1
    s=s+f
    n=n//10
print("sum:",s)
if copy==s:
    print(copy,"is a strong number")
else:
    print(copy,"is not a strong number")