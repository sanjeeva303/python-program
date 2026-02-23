mark1 = float(input("Enter marks for Subject 1: "))   # first subject
mark2 = float(input("Enter marks for Subject 2: "))   # second subject
mark3 = float(input("Enter marks for Subject 3: "))   # third subject
average = (mark1 + mark2 + mark3) / 3   # formula for average
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"
print("Average Marks:", average)
print("Grade:", grade)