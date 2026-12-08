#find product of digits of number
num=int(input("Enter a number:  "))
product=1
while num>0:
    digit=num%10
    product=digit*product
    num=num//10
print("the product of digits",product)