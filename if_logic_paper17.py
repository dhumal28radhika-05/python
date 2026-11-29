#bonus
employee=input("enter employee name:  ")
emp_salary=float(input("enter employee salary: "))
emp_experience=int(input("enter employee experience:  "))
bonus_percentage=int(input("enter employees bonus percentage:  "))
if bonus_percentage<=20 and bonus_percentage>0:
    bonus=emp_salary*bonus_percentage/100   
print("employeee bonus",bonus)
print("total salary:  ",bonus+emp_salary)
