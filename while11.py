#palindrome number
num=int(input("Enter a number:  "))
original=num
rev=0
while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10
print("reverse number is:  ",rev)
if original==rev:
    print("No. is palindrome: ")
else:
    print("no is not palindrome: ")