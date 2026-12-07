#Armstrong number
num=int(input("Enter a number:  "))
temp=num
n=len(str(num))
armstrong_no=0
while num>0:
    digit=num%10
    armstrong_no= armstrong_no+digit**n
    num=num//10
if armstrong_no==temp:
    print("the number is armstrong no.")
else:
    print("the number is not armstrong no.")

