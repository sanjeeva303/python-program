text = input("Enter a word: ")   # input string

# Reversing the string
reverse_text = text[::-1]   # slicing method to reverse

# Checking if original and reversed strings are same
if text == reverse_text:
    print(text, "is a Palindrome")
else:
    print(text, "is not a Palindrome")