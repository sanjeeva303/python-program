year = int(input("Enter a year: "))   # input year
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")   # if condition is true
else:
    print(year, "is not a Leap Year")   # if condition is false