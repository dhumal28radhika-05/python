'''# valid date and month
day=int(input("Enter a Date:  "))
month=int(input("Enter a month: "))
year=int(input("enter a year:  "))
if day>0 and day<=31:
    print("valid date:  ",day)
else:
    print("Invalid date")

if month>0 and month<=12:
    print("Enter a month: ",month)
    if (month==1,month==3,month==5,month==7,month==8,month==10,month==12):
        print("the month has 31 days")
    elif(month==4,month==6,month==9,month==11):
        print("the month has 30 days")
    elif(month==2):
        print("the month is februvary")
    else:
        print("invalid month")
if year%400==0 or(year%4==0 and year%100!=0):     
    print("year is leap year",year)
else:
    print("not a leap year",year) '''

day = int(input("Enter a date: "))
month = int(input("Enter a month (1-12): "))
year = int(input("Enter a year: "))

# Check month and date
if month > 0 and month <= 12:

    if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:

        if day >= 1 and day <= 31:
            print("Valid date")
        else:
            print("Invalid date")

    elif month == 4 or month == 6 or month == 9 or month == 11:

        if day >= 1 and day <= 30:
            print("Valid date")
        else:
            print("Invalid date")

    elif month == 2:

        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

            if day >= 1 and day <= 29:
                print("Valid date")
            else:
                print("Invalid date")

        else:
            if day >= 1 and day <= 28:
                print("Valid date")
            else:
                print("Invalid date")

else:
    print("Invalid month")

# Check leap year
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")




