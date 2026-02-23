number = int(input("Enter a number: "))   # input number
print("Multiplication Table of", number)

for i in range(1, 11):   # loop from 1 to 10
    result = number * i  # calculating multiplication
    print(number, "x", i, "=", result)   # displaying result