#multiplication table 

num = int(input("Enter a number for multiplication table: "))

i = 1

while i <= 10:
    mul = num*i
    print(num, "*", i, "=", mul)
    i = i + 1

print("Multiplication table completed!")
