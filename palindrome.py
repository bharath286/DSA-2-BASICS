#code to check the palindrome numbers
n=int(input("enter a number:"))
original=n
rev=0
while n!=0:
    n1=n%10
    rev=(rev*10)+n1
    n=n//10
print("reverse:",rev)
if original==rev:
    print(original," is a palindrome")
else:
    print(original,"is not a palindrome number")