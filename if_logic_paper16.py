#Create a simple calculator using operators (+, -, *, /).
a=int(input("Enter a number:  "))
b=int(input("Enter a number:  "))
op=input("Enter the operatior you want(+,-,*,/):\n")
if op=="+":
    print("adding two numbers: ",a+b)
elif op== "-":
    print("substracting two numbers;  ",a-b)
elif op== "*":
    print("multiplying two numbers:  ",a*b)
elif op== "/":
    print("dividing two numbers:  ",a/b)
else:
    print("not valid")