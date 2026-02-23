number = int(input("Enter a number: "))   # input number

# Checking if number is greater than 1
if number > 1:
    for i in range(2, number):
        if number % i == 0:   # check divisibility
            print(number, "is not a Prime Number")
            break
    else:
        print(number, "is a Prime Number")
else:
    print(number, "is not a Prime Number")