#code to print harshid's or naven's number
n=int(input("enter a numbe:"))
s=0
copy=n
while n!=0:
    n1=n%10
    s+=n1
    n=n//10
print("the sum",s)
if (copy%s==0):
    print(copy,"is harshd's number")
else:
    print(copy,"is not a harshd's number")