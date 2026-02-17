#code for happy number
n=int(input(" enter a number:"))
while  n!=1 and n!=4:
    s = 0
    while n > 0:
        n1 = n % 10
        s += n1 **2
        n = n // 10
    n = s
if n==1:
    print("happy no")
else:
    print("not a happy number")