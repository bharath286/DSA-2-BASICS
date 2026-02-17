#code to add sum of digits in a userdefined number
n=int(input("enter a number:"))
s=0
while n!=0:
    n1=n%10
    n=n//10
    s+=n1
print("sum of digits:",s)