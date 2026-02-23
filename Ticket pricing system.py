age = int(input("Enter your age: "))   # input age
if age < 5:
    price = 0              # free ticket for small children
elif age <= 18:
    price = 100            # child ticket price
elif age <= 60:
    price = 200            # adult ticket price
else:
    price = 150            # senior citizen price
print("Your Ticket Price is:", price)