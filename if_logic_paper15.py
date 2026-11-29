a=int(input("Enter a number:  "))
b=int(input("Enter a number:"))
c=int(input("Enter a number:  "))
if a>b and a>c:
    print("the greatest number from 3 is:  ",a)
elif b>a and b>c:
    print("the greatest number from 3 is:   ",b)
else:
    print("the greatest number from 3 is:   ",c)
if a<b and a<c:
    print("the smallest number from 3 is: ",a)
if b<c:
    print("the second greatest number is:  ",b)
else:
    print("the second greatest number is: ",c)

    
