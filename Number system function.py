def convert_number(num):
    
    # Converting number into different number systems
    binary_value = bin(num)        # convert to binary
    octal_value = oct(num)         # convert to octal
    hex_value = hex(num)           # convert to hexadecimal
    
    # Displaying results
    print("Binary Value:", binary_value)
    print("Octal Value:", octal_value)
    print("Hexadecimal Value:", hex_value)

# Taking input from user
number = int(input("Enter a decimal number: "))

# Calling the function
convert_number(number)