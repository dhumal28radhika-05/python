#count digits and sum of digits
num=int(input("Enter a number:  "))
digit=0
sum=0
i=0
while num>0:
    digit=num%10
    sum=sum+digit
    num=num//10
    i=i+1
    print("digits are:  ",digit)
    print("count of digit are:",i)
    print("sum of digits: ",sum)

    