#Check whether a number is a two-digit number and divisible by 7.
a=int(input("Enter a number :  "))
if a>=10 and a<=99:
    if a%7==0:
        print("the given number is a two digit number and divisible by 7")
    else:
        print("the given number is a two digit number but not divisible by 7")
else:
    print("the given number is not a two digit number")
    