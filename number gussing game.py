import random   # importing random module

# Generating a random number between 1 and 10
secret_number = random.randint(1, 10)

# Taking guess from user
guess = int(input("Guess a number between 1 and 10: "))

# Checking the guess
if guess == secret_number:
    print("Congratulations! You guessed correctly.")
else:
    print("Wrong guess!")
    print("The correct number was:", secret_number)