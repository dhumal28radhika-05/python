#Write a program to check whether three sides can form a valid triangle.

a=int(input("Enter the first side of triangle:  "))
b=int(input("Enter the second side of triangle:  "))
c=int(input("Enter the third side of triangle:  "))
if a+b>c or b+c>a or c+a>b:
    print("the given sides forms a valid triangle")
else:
    print("the given sides does not form a valid triangle")
    
