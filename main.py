#   5)  Input a year and check whether it is a leap year.
#A year is a leap year if divisible by 4 and not divisible
year=int(input("Enter the year you want to check:"))
if year%4==0:
    if year%100!=0:
        print("LEAP YEAR!!!!!")
else:
     print("NOT A LEAP YEAR")