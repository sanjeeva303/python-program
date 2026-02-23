number = int(input("Enter a number: "))   # input number
factorial = 1   # starting value
if number < 0:
    print("Factorial does not exist for negative numbers")

else:
    for i in range(1, number + 1):
        factorial = factorial * i   # multiplying numbers
    print("Factorial of", number, "is", factorial)