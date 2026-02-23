temperature = float(input("Enter temperature value: "))   # input temperature
unit = input("Enter unit (C for Celsius, F for Fahrenheit): ")   # input unit
if unit == "C":
    result = (temperature * 9/5) + 32
    print("Temperature in Fahrenheit:", result)

elif unit == "F":
    # Convert Fahrenheit to Celsius
    result = (temperature - 32) * 5/9
    print("Temperature in Celsius:", result)

else:
    # If user enters wrong unit
    print("Invalid unit entered")