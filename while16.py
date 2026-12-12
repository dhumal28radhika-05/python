#perfect number

num = int(input("Enter a number: "))

temp = num
i = 1
perfect_no = 0

while i < num:
    if num % i == 0:
        perfect_no = perfect_no + i
    i = i + 1

print("Sum of factors:", perfect_no)

if perfect_no == temp:
    print("The number is a perfect number")
else:
    print("The number is not a perfect number")
