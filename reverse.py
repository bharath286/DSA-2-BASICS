#reverse of number
n=int(input("enter a number:"))
rev=0
while n!=0:
    n1=n%10
    rev=(rev*10)+n1
    n=n//10
print("reverse:",rev)
