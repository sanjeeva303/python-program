def analyze_text(text):
    
    # Calculating different values
    length = len(text)                 # total characters
    words = len(text.split())          # total words
    uppercase = text.upper()           # convert to uppercase
    lowercase = text.lower()           # convert to lowercase
    
    # Displaying results
    print("Total Characters:", length)
    print("Total Words:", words)
    print("Uppercase:", uppercase)
    print("Lowercase:", lowercase)

# Taking input from user
user_text = input("Enter a sentence: ")

# Calling the function
analyze_text(user_text)